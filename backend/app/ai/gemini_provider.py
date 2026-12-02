"""Gemini (Google Generative Language REST API) provider.

Uses plain HTTPS through an injectable transport.
The API key is sent in the x-goog-api-key header and is never logged.
"""

import json
import logging
import re
import socket
import urllib.error
import urllib.request
from collections.abc import Callable

from app.ai.llm_provider import (
    LLMAuthError,
    LLMMalformedResponseError,
    LLMNotConfiguredError,
    LLMProviderError,
    LLMRateLimitError,
    LLMRequest,
    LLMTimeoutError,
)

logger = logging.getLogger(__name__)

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"

Transport = Callable[
    [str, dict[str, str], bytes, float],
    tuple[int, str],
]


def urllib_transport(
    url: str,
    headers: dict[str, str],
    body: bytes,
    timeout: float,
) -> tuple[int, str]:

    request = urllib.request.Request(
        url,
        data=body,
        headers=headers,
        method="POST",
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=timeout,
        ) as response:

            return (
                response.status,
                response.read().decode("utf-8", errors="replace"),
            )

    except urllib.error.HTTPError as exc:

        return (
            exc.code,
            exc.read().decode("utf-8", errors="replace"),
        )

    except (TimeoutError, socket.timeout) as exc:
        raise LLMTimeoutError() from exc

    except urllib.error.URLError as exc:

        if isinstance(exc.reason, (TimeoutError, socket.timeout)):
            raise LLMTimeoutError() from exc

        logger.exception("Gemini network connection failed")
        raise LLMProviderError() from exc


_FENCE = re.compile(
    r"^```(?:json)?\s*|\s*```$",
    re.IGNORECASE,
)


def _safe_error_details(text: str) -> str:
    """Extract a short, sanitized provider error without exposing secrets."""

    try:
        payload = json.loads(text)

        error = payload.get("error", {})

        message = error.get("message", "No error message returned")
        status = error.get("status", "UNKNOWN")
        code = error.get("code", "UNKNOWN")

        message = str(message)[:500]

        # Defensive redaction.
        message = re.sub(
            r"AIza[0-9A-Za-z_-]{20,}",
            "[REDACTED]",
            message,
        )

        return f"HTTP {code} | {status} | {message}"

    except (ValueError, TypeError, AttributeError):
        return "Provider returned an unreadable error response"


class GeminiProvider:

    name = "gemini"

    def __init__(
        self,
        api_key: str,
        model: str = "gemini-2.0-flash",
        timeout: float = 30.0,
        transport: Transport | None = None,
    ) -> None:

        self.api_key = api_key
        self.model = model
        self.timeout = timeout
        self._transport = transport or urllib_transport

    def generate_json(
        self,
        request: LLMRequest,
    ) -> dict:

        if not self.api_key:
            raise LLMNotConfiguredError()

        body = json.dumps(
            {
                "systemInstruction": {
                    "parts": [
                        {"text": request.system}
                    ]
                },
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {"text": request.prompt}
                        ],
                    }
                ],
                "generationConfig": {
                    "temperature": request.temperature,
                    "maxOutputTokens": request.max_output_tokens,
                    "responseMimeType": "application/json",
                },
            }
        ).encode("utf-8")

        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": self.api_key,
        }

        url = (
            f"{BASE_URL}/"
            f"{self.model}:generateContent"
        )

        status, response_text = self._transport(
            url,
            headers,
            body,
            self.timeout,
        )

        self._raise_for_status(
            status,
            response_text,
        )

        return self._parse(response_text)

    @staticmethod
    def _raise_for_status(
        status: int,
        text: str,
    ) -> None:

        if status == 200:
            return

        details = _safe_error_details(text)

        logger.error(
            "Gemini API request failed: %s",
            details,
        )

        if status in (401, 403):
            raise LLMAuthError()

        if status == 400:
            if (
                "API_KEY_INVALID" in text
                or "API key not valid" in text
            ):
                raise LLMAuthError()

            raise LLMProviderError()

        if status == 429:
            raise LLMRateLimitError()

        if status in (408, 504):
            raise LLMTimeoutError()

        raise LLMProviderError()

    @staticmethod
    def _parse(text: str) -> dict:

        try:

            payload = json.loads(text)

            parts = (
                payload["candidates"][0]["content"]["parts"]
            )

            answer = "".join(
                part.get("text", "")
                for part in parts
            ).strip()

        except (
            ValueError,
            KeyError,
            IndexError,
            TypeError,
            AttributeError,
        ) as exc:

            logger.exception(
                "Gemini returned an invalid response structure"
            )

            raise LLMMalformedResponseError() from exc

        if not answer:
            raise LLMMalformedResponseError()

        try:

            data = json.loads(
                _FENCE.sub("", answer)
            )

        except ValueError as exc:

            logger.exception(
                "Gemini returned invalid JSON content"
            )

            raise LLMMalformedResponseError() from exc

        if not isinstance(data, dict):
            raise LLMMalformedResponseError()

        return data
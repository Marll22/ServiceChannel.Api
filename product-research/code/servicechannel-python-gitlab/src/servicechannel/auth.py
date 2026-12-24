import asyncio
import logging
import time
from typing import Dict, Optional

import httpx
from pydantic import BaseModel

from .config import ServiceChannelConfig

log = logging.getLogger(__name__)
auth_log = logging.getLogger(f"{__name__}.flow")  # Detailed auth flow logging


class ChannelAuthResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
    refresh_token: str


class ServiceChannelOAuth2(httpx.Auth):
    """
    HTTPX Auth class that obtains and refreshes an OAuth2 bearer token
    via password/refresh grants, attaching it to each request.
    """

    requires_request_body = False
    requires_response_body = False

    def __init__(self, config: ServiceChannelConfig):
        self._token_url = str(config.token_url)
        self._b64_credentials = config.b64_encoded_credentials
        self._username = config.username
        self._password = config.password  # SecretStr

        self._access_token: Optional[str] = None
        self._refresh_token: Optional[str] = None
        self._expiry: float = 0
        self._lock = asyncio.Lock()
        self._buffer = 60  # secs before real expiry

    async def _fetch_token(self, data: Dict[str, str]) -> ChannelAuthResponse:
        headers = {
            "Authorization": f"Basic {self._b64_credentials}",
            "Content-Type": "application/x-www-form-urlencoded",
        }
        # **Use a fresh client** so we don’t recurse into async_auth_flow
        async with httpx.AsyncClient() as auth_client:
            resp = await auth_client.post(self._token_url, data=data, headers=headers)
            resp.raise_for_status()
            return ChannelAuthResponse.model_validate(resp.json())

    async def _acquire(self) -> None:
        log.info(f"Acquiring new token with password grant for user: {self._username}")
        payload = {
            "grant_type": "password",
            "username": self._username,
            "password": self._password.get_secret_value(),
        }
        data = await self._fetch_token(payload)
        self._access_token = data.access_token
        self._refresh_token = data.refresh_token
        self._expiry = time.time() + data.expires_in - self._buffer
        log.debug(f"Token will expire at {time.ctime(self._expiry)} (with {self._buffer}s buffer)")

    async def _refresh(self) -> None:
        if not self._refresh_token:
            await self._acquire()
            return
        payload = {
            "grant_type": "refresh_token",
            "refresh_token": self._refresh_token,
        }
        data = await self._fetch_token(payload)
        self._access_token = data.access_token
        # only replace if server gave a new one
        if data.refresh_token:
            self._refresh_token = data.refresh_token
        self._expiry = time.time() + data.expires_in - self._buffer

    async def async_auth_flow(self, request: httpx.Request):
        # 1️⃣ Ensure we have a valid token under lock
        async with self._lock:
            if not self._access_token or time.time() >= self._expiry:
                # prefer refresh when possible
                if self._refresh_token:
                    await self._refresh()
                else:
                    await self._acquire()

        # 2️⃣ Attach it
        request.headers["Authorization"] = f"Bearer {self._access_token}"
        # dispatch
        response = yield request

        # 3️⃣ On 401/403, try one refresh + retry
        if response.status_code in (401, 403):
            auth_log.warning(
                f"Auth challenge received",
                extra={
                    "status_code": response.status_code,
                    "url": str(request.url),
                    "method": request.method,
                }
            )
            async with self._lock:
                await self._refresh()
            request.headers["Authorization"] = f"Bearer {self._access_token}"
            auth_log.info("Retrying request with refreshed token")
            yield request

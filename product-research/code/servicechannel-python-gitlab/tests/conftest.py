import asyncio
import random

import pytest
from pydantic import HttpUrl, SecretStr

from servicechannel.client import ServiceChannel
from servicechannel.config import ServiceChannelConfig


@pytest.fixture(scope="session")
def base_sandbox_service_config_details() -> dict:
    """
    Provides the common details for the sandbox environment.
    Hardcoded for now, **strongly recommend moving to environment variables.**
    """
    return {
        "client_id": "SB.2014917243.70943550-9974-41E7-8B38-CA8C8C024262",
        "client_secret": SecretStr("1C600CB7-4D24-4787-BB3E-ACD2B2FBF745"),
        "base_url": HttpUrl("https://sb2api.servicechannel.com/v3"),
        "token_url": HttpUrl("https://sb2login.servicechannel.com/oauth/token"),
    }


@pytest.fixture
async def service_channel_sandbox_provider(
    base_sandbox_service_config_details: dict,
) -> ServiceChannel:
    """
    Initializes and yields a ServiceChannel client configured for the 'provider'
    sandbox account.
    """
    config = ServiceChannelConfig(
        **base_sandbox_service_config_details,
        username="TestApi1",  # Hardcoded provider username
        password=SecretStr("TestApi123"),  # Hardcoded provider password
    )
    client = ServiceChannel(config)
    try:
        # Sleep between 2-7 seconds to avoid hitting rate limits for token
        await asyncio.sleep(random.uniform(2, 7))
        await client.initialize()
        yield client
    finally:
        if client._client and not client._client.is_closed:
            await client._client.aclose()


@pytest.fixture
async def service_channel_sandbox_subscriber(
    base_sandbox_service_config_details: dict,
) -> ServiceChannel:
    """
    Initializes and yields a ServiceChannel client configured for the 'subscriber'
    sandbox account.
    """
    config = ServiceChannelConfig(
        **base_sandbox_service_config_details,
        username="Sc-Dev1",  # Hardcoded subscriber username
        password=SecretStr("servicechannel1"),  # Hardcoded subscriber password
    )
    client = ServiceChannel(config)
    try:
        await asyncio.sleep(random.uniform(2, 7))
        await client.initialize()
        yield client
    finally:
        if client._client and not client._client.is_closed:
            await client._client.aclose()

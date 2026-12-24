import pytest

from servicechannel.client import ServiceChannel


@pytest.mark.asyncio
async def test_provider_client_initialization_sets_token(
    service_channel_sandbox_provider: ServiceChannel,
):
    assert (
        service_channel_sandbox_provider._client.auth._access_token is not None
    ), "Access token was not set"
    assert (
        service_channel_sandbox_provider._client.auth._refresh_token is not None
    ), "Refresh token was not set"


@pytest.mark.asyncio
async def test_subscriber_client_initialization_sets_token(
    service_channel_sandbox_subscriber: ServiceChannel,
):
    assert service_channel_sandbox_subscriber._client.auth._access_token is not None
    assert service_channel_sandbox_subscriber._client.auth._refresh_token is not None

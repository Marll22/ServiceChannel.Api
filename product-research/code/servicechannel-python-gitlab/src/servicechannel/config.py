import base64

from pydantic import BaseModel, HttpUrl, SecretStr


class ServiceChannelConfig(BaseModel):
    client_id: str
    client_secret: SecretStr
    username: str
    password: SecretStr
    base_url: HttpUrl
    token_url: HttpUrl
    concurrent_requests_limit: int = 5
    timeout_s: int = 180

    @property
    def b64_encoded_credentials(self) -> str:
        credentials = f"{self.client_id}:{self.client_secret.get_secret_value()}"
        return base64.b64encode(credentials.encode()).decode()

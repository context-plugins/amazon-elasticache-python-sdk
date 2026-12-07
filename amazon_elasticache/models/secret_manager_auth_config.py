from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecretManagerAuthConfig(SdkBaseModel):
    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """The ARN of the secret in AWS Secrets Manager that contains the credentials for authenticating with the source."""


class SecretManagerAuthConfigDict(TypedDict):
    secret_arn: NotRequired[str]

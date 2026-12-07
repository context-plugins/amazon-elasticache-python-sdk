from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secret_manager_auth_config import SecretManagerAuthConfig, SecretManagerAuthConfigDict


class SourceAuthenticationConfiguration(SdkBaseModel):
    secret_manager_config: Optional[SecretManagerAuthConfig] = Field(default=UNSET, alias="SecretManagerConfig")


class SourceAuthenticationConfigurationDict(TypedDict):
    secret_manager_config: NotRequired[SecretManagerAuthConfigDict]

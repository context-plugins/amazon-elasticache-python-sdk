from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_tls_mode import SourceTlsModeOrStr


class SourceTlsConfiguration(SdkBaseModel):
    source_tls_mode: Optional[SourceTlsModeOrStr] = Field(default=UNSET, alias="SourceTlsMode")
    """The TLS mode to use when connecting to the source. Valid values are none and verify-ca."""

    source_tls_certificate: Optional[str] = Field(default=UNSET, alias="SourceTlsCertificate")
    """The TLS certificate used to verify the identity of the source during migration."""


class SourceTlsConfigurationDict(TypedDict):
    source_tls_mode: NotRequired[SourceTlsModeOrStr]
    source_tls_certificate: NotRequired[str]

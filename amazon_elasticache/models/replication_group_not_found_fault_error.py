from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ReplicationGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]

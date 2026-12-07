from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ReplicationGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]

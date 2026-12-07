from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservedCacheNodesOfferingNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ReservedCacheNodesOfferingNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservedCacheNodesOfferingNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ReservedCacheNodesOfferingNotFoundFaultDict(TypedDict):
    message: NotRequired[str]

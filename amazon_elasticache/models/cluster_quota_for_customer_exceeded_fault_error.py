from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterQuotaForCustomerExceededFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ClusterQuotaForCustomerExceededFaultErrorDict(TypedDict):
    message: NotRequired[str]

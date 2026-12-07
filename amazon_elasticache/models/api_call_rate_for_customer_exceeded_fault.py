from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiCallRateForCustomerExceededFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ApiCallRateForCustomerExceededFaultDict(TypedDict):
    message: NotRequired[str]

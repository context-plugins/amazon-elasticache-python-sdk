from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecurringCharge(SdkBaseModel):
    recurring_charge_amount: Optional[float] = Field(default=UNSET, alias="RecurringChargeAmount")
    """The monetary amount of the recurring charge."""

    recurring_charge_frequency: Optional[str] = Field(default=UNSET, alias="RecurringChargeFrequency")
    """The frequency of the recurring charge."""


class RecurringChargeDict(TypedDict):
    recurring_charge_amount: NotRequired[float]
    recurring_charge_frequency: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SlotMigration(SdkBaseModel):
    progress_percentage: Optional[float] = Field(default=UNSET, alias="ProgressPercentage")
    """The percentage of the slot migration that is complete."""


class SlotMigrationDict(TypedDict):
    progress_percentage: NotRequired[float]

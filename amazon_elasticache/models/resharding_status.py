from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .slot_migration import SlotMigration, SlotMigrationDict


class ReshardingStatus(SdkBaseModel):
    slot_migration: Optional[SlotMigration] = Field(default=UNSET, alias="SlotMigration")


class ReshardingStatusDict(TypedDict):
    slot_migration: NotRequired[SlotMigrationDict]

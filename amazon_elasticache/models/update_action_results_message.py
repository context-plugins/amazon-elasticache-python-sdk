from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .processed_update_action import ProcessedUpdateAction, ProcessedUpdateActionDict
from .unprocessed_update_action import UnprocessedUpdateAction, UnprocessedUpdateActionDict


class UpdateActionResultsMessage(SdkBaseModel):
    processed_update_actions: Optional[list[ProcessedUpdateAction]] = Field(
        default=UNSET, alias="ProcessedUpdateActions"
    )
    """Update actions that have been processed successfully"""

    unprocessed_update_actions: Optional[list[UnprocessedUpdateAction]] = Field(
        default=UNSET, alias="UnprocessedUpdateActions"
    )
    """Update actions that haven't been processed successfully"""


class UpdateActionResultsMessageDict(TypedDict):
    processed_update_actions: NotRequired[list[ProcessedUpdateActionDict]]
    unprocessed_update_actions: NotRequired[list[UnprocessedUpdateActionDict]]

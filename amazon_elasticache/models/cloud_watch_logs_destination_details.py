from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLogsDestinationDetails(SdkBaseModel):
    log_group: Optional[str] = Field(default=UNSET, alias="LogGroup")
    """The name of the CloudWatch Logs log group."""


class CloudWatchLogsDestinationDetailsDict(TypedDict):
    log_group: NotRequired[str]

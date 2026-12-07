from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_destination_details import CloudWatchLogsDestinationDetails, CloudWatchLogsDestinationDetailsDict
from .kinesis_firehose_destination_details import (
    KinesisFirehoseDestinationDetails,
    KinesisFirehoseDestinationDetailsDict,
)


class DestinationDetails(SdkBaseModel):
    cloud_watch_logs_details: Optional[CloudWatchLogsDestinationDetails] = Field(
        default=UNSET, alias="CloudWatchLogsDetails"
    )
    kinesis_firehose_details: Optional[KinesisFirehoseDestinationDetails] = Field(
        default=UNSET, alias="KinesisFirehoseDetails"
    )


class DestinationDetailsDict(TypedDict):
    cloud_watch_logs_details: NotRequired[CloudWatchLogsDestinationDetailsDict]
    kinesis_firehose_details: NotRequired[KinesisFirehoseDestinationDetailsDict]

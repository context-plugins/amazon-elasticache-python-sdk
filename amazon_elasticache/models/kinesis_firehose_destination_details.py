from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisFirehoseDestinationDetails(SdkBaseModel):
    delivery_stream: Optional[str] = Field(default=UNSET, alias="DeliveryStream")
    """The name of the Kinesis Data Firehose delivery stream."""


class KinesisFirehoseDestinationDetailsDict(TypedDict):
    delivery_stream: NotRequired[str]

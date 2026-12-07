from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_details import DestinationDetails, DestinationDetailsDict
from .enums.destination_type import DestinationTypeOrStr
from .enums.log_format import LogFormatOrStr
from .enums.log_type import LogTypeOrStr


class PendingLogDeliveryConfiguration(SdkBaseModel):
    log_type: Optional[LogTypeOrStr] = Field(default=UNSET, alias="LogType")
    """Refers to slow-log or engine-log.."""

    destination_type: Optional[DestinationTypeOrStr] = Field(default=UNSET, alias="DestinationType")
    """Returns the destination type, either CloudWatch Logs or Kinesis Data Firehose."""

    destination_details: Optional[DestinationDetails] = Field(default=UNSET, alias="DestinationDetails")
    log_format: Optional[LogFormatOrStr] = Field(default=UNSET, alias="LogFormat")
    """Returns the log format, either JSON or TEXT"""


class PendingLogDeliveryConfigurationDict(TypedDict):
    log_type: NotRequired[LogTypeOrStr]
    destination_type: NotRequired[DestinationTypeOrStr]
    destination_details: NotRequired[DestinationDetailsDict]
    log_format: NotRequired[LogFormatOrStr]

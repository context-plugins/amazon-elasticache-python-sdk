from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationTypePendingLogDeliveryConfiguration(str, Enum):
    """Returns the destination type, either CloudWatch Logs or Kinesis Data Firehose."""

    CLOUDWATCH_LOGS = "cloudwatch-logs"
    KINESIS_FIREHOSE = "kinesis-firehose"

    __str__ = str.__str__


DestinationTypePendingLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    DestinationTypePendingLogDeliveryConfiguration | str,
    open_enum_validator(DestinationTypePendingLogDeliveryConfiguration),
]

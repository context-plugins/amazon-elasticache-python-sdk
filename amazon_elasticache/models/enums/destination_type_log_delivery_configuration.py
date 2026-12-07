from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationTypeLogDeliveryConfiguration(str, Enum):
    """Returns the destination type, either cloudwatch-logs or kinesis-firehose."""

    CLOUDWATCH_LOGS = "cloudwatch-logs"
    KINESIS_FIREHOSE = "kinesis-firehose"

    __str__ = str.__str__


DestinationTypeLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    DestinationTypeLogDeliveryConfiguration | str, open_enum_validator(DestinationTypeLogDeliveryConfiguration)
]

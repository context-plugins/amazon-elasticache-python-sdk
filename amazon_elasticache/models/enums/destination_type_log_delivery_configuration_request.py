from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationTypeLogDeliveryConfigurationRequest(str, Enum):
    """Specify either cloudwatch-logs or kinesis-firehose as the destination type."""

    CLOUDWATCH_LOGS = "cloudwatch-logs"
    KINESIS_FIREHOSE = "kinesis-firehose"

    __str__ = str.__str__


DestinationTypeLogDeliveryConfigurationRequestOrStr: TypeAlias = Annotated[
    DestinationTypeLogDeliveryConfigurationRequest | str,
    open_enum_validator(DestinationTypeLogDeliveryConfigurationRequest),
]

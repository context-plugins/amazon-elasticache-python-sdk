from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogFormatPendingLogDeliveryConfiguration(str, Enum):
    """Returns the log format, either JSON or TEXT"""

    TEXT = "text"
    JSON = "json"

    __str__ = str.__str__


LogFormatPendingLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    LogFormatPendingLogDeliveryConfiguration | str, open_enum_validator(LogFormatPendingLogDeliveryConfiguration)
]

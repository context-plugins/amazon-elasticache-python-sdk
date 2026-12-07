from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogFormatLogDeliveryConfiguration(str, Enum):
    """Returns the log format, either JSON or TEXT."""

    TEXT = "text"
    JSON = "json"

    __str__ = str.__str__


LogFormatLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    LogFormatLogDeliveryConfiguration | str, open_enum_validator(LogFormatLogDeliveryConfiguration)
]

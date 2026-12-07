from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogFormatLogDeliveryConfigurationRequest(str, Enum):
    """Specifies either JSON or TEXT"""

    TEXT = "text"
    JSON = "json"

    __str__ = str.__str__


LogFormatLogDeliveryConfigurationRequestOrStr: TypeAlias = Annotated[
    LogFormatLogDeliveryConfigurationRequest | str, open_enum_validator(LogFormatLogDeliveryConfigurationRequest)
]

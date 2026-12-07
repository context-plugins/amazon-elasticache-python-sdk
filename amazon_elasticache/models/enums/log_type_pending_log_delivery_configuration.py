from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogTypePendingLogDeliveryConfiguration(str, Enum):
    """Refers to slow-log or engine-log.."""

    SLOW_LOG = "slow-log"
    ENGINE_LOG = "engine-log"

    __str__ = str.__str__


LogTypePendingLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    LogTypePendingLogDeliveryConfiguration | str, open_enum_validator(LogTypePendingLogDeliveryConfiguration)
]

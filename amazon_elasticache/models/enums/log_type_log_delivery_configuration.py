from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogTypeLogDeliveryConfiguration(str, Enum):
    """Refers to slow-log or engine-log."""

    SLOW_LOG = "slow-log"
    ENGINE_LOG = "engine-log"

    __str__ = str.__str__


LogTypeLogDeliveryConfigurationOrStr: TypeAlias = Annotated[
    LogTypeLogDeliveryConfiguration | str, open_enum_validator(LogTypeLogDeliveryConfiguration)
]

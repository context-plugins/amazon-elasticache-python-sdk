from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceUpdateSeverity(str, Enum):
    """The severity of the service update"""

    CRITICAL = "critical"
    IMPORTANT = "important"
    MEDIUM = "medium"
    LOW = "low"

    __str__ = str.__str__


ServiceUpdateSeverityOrStr: TypeAlias = Annotated[
    ServiceUpdateSeverity | str, open_enum_validator(ServiceUpdateSeverity)
]

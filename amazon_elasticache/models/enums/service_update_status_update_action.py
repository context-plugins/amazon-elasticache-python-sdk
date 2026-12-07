from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceUpdateStatusUpdateAction(str, Enum):
    """The status of the service update"""

    AVAILABLE = "available"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    __str__ = str.__str__


ServiceUpdateStatusUpdateActionOrStr: TypeAlias = Annotated[
    ServiceUpdateStatusUpdateAction | str, open_enum_validator(ServiceUpdateStatusUpdateAction)
]

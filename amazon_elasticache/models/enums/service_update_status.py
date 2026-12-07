from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceUpdateStatus(str, Enum):
    AVAILABLE = "available"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    __str__ = str.__str__


ServiceUpdateStatusOrStr: TypeAlias = Annotated[ServiceUpdateStatus | str, open_enum_validator(ServiceUpdateStatus)]

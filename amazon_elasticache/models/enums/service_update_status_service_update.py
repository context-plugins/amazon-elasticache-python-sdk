from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceUpdateStatusServiceUpdate(str, Enum):
    """The status of the service update"""

    AVAILABLE = "available"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    __str__ = str.__str__


ServiceUpdateStatusServiceUpdateOrStr: TypeAlias = Annotated[
    ServiceUpdateStatusServiceUpdate | str, open_enum_validator(ServiceUpdateStatusServiceUpdate)
]

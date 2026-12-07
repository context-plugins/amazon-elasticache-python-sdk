from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceUpdateType(str, Enum):
    """Reflects the nature of the service update"""

    SECURITY_UPDATE = "security-update"

    __str__ = str.__str__


ServiceUpdateTypeOrStr: TypeAlias = Annotated[ServiceUpdateType | str, open_enum_validator(ServiceUpdateType)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MultiAz(str, Enum):
    """A flag indicating if you have Multi-AZ enabled to enhance fault tolerance. For more information, see Minimizing
    Downtime: Multi-AZ"""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


MultiAzOrStr: TypeAlias = Annotated[MultiAz | str, open_enum_validator(MultiAz)]

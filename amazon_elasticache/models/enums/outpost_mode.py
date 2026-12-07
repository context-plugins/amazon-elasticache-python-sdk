from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutpostMode(str, Enum):
    """Specifies whether the nodes in the cluster are created in a single outpost or across multiple outposts."""

    SINGLE_OUTPOST = "single-outpost"
    CROSS_OUTPOST = "cross-outpost"

    __str__ = str.__str__


OutpostModeOrStr: TypeAlias = Annotated[OutpostMode | str, open_enum_validator(OutpostMode)]

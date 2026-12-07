from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurabilityVariantXgnqjm(str, Enum):
    """Specifies the durability setting for the replication group. Use this parameter to change the durability mode of
    an existing replication group, for example from sync to async or vice versa. For more information, see
    Durability."""

    DEFAULT = "default"
    ASYNC = "async"
    SYNC = "sync"
    DISABLED = "disabled"

    __str__ = str.__str__


DurabilityVariantXgnqjmOrStr: TypeAlias = Annotated[
    DurabilityVariantXgnqjm | str, open_enum_validator(DurabilityVariantXgnqjm)
]

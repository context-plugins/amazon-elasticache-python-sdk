from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataTiering(str, Enum):
    """Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This
    parameter must be set to true when using r6gd nodes. For more information, see Data tiering."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


DataTieringOrStr: TypeAlias = Annotated[DataTiering | str, open_enum_validator(DataTiering)]

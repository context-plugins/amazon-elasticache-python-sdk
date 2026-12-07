from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SlaMet(str, Enum):
    """If yes, all nodes in the replication group have been updated by the recommended apply-by date. If no, at least
    one node in the replication group have not been updated by the recommended apply-by date. If N/A, the replication
    group was created after the recommended apply-by date."""

    YES = "yes"
    NO = "no"
    N_A = "n/a"

    __str__ = str.__str__


SlaMetOrStr: TypeAlias = Annotated[SlaMet | str, open_enum_validator(SlaMet)]

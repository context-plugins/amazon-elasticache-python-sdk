from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeType(str, Enum):
    """Indicates whether a change to the parameter is applied immediately or requires a reboot for the change to be
    applied. You can force a reboot or wait until the next maintenance window's reboot. For more information, see
    Rebooting a Cluster."""

    IMMEDIATE = "immediate"
    REQUIRES_REBOOT = "requires-reboot"

    __str__ = str.__str__


ChangeTypeOrStr: TypeAlias = Annotated[ChangeType | str, open_enum_validator(ChangeType)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Durability(str, Enum):
    """Specifies the durability setting for the replication group. When set to default, the service determines the
    effective durability based on the engine version, cluster mode, and other parameters. The resolved setting is
    reflected in the EffectiveDurability property of the replication group. For more information, see Durability."""

    DEFAULT = "default"
    ASYNC = "async"
    SYNC = "sync"
    DISABLED = "disabled"

    __str__ = str.__str__


DurabilityOrStr: TypeAlias = Annotated[Durability | str, open_enum_validator(Durability)]

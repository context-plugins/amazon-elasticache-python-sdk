from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EffectiveDurability(str, Enum):
    """The effective durability of the replication group. When Durability is set to default, the service resolves the
    actual durability based on the engine version, cluster mode, and other parameters. This field reflects the resolved
    value. For more information, see Configuring Durability."""

    ASYNC = "async"
    SYNC = "sync"
    DISABLED = "disabled"

    __str__ = str.__str__


EffectiveDurabilityOrStr: TypeAlias = Annotated[EffectiveDurability | str, open_enum_validator(EffectiveDurability)]

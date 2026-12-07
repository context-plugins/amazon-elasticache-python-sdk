from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeUpdateInitiatedBy(str, Enum):
    """Reflects whether the update was initiated by the customer or automatically applied"""

    SYSTEM = "system"
    CUSTOMER = "customer"

    __str__ = str.__str__


NodeUpdateInitiatedByOrStr: TypeAlias = Annotated[
    NodeUpdateInitiatedBy | str, open_enum_validator(NodeUpdateInitiatedBy)
]

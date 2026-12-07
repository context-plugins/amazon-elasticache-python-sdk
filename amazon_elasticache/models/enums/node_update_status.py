from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NodeUpdateStatus(str, Enum):
    """The update status of the node"""

    NOT_APPLIED = "not-applied"
    WAITING_TO_START = "waiting-to-start"
    IN_PROGRESS = "in-progress"
    STOPPING = "stopping"
    STOPPED = "stopped"
    COMPLETE = "complete"

    __str__ = str.__str__


NodeUpdateStatusOrStr: TypeAlias = Annotated[NodeUpdateStatus | str, open_enum_validator(NodeUpdateStatus)]

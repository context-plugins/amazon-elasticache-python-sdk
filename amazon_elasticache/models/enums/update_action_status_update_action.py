from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateActionStatusUpdateAction(str, Enum):
    """The status of the update action"""

    NOT_APPLIED = "not-applied"
    WAITING_TO_START = "waiting-to-start"
    IN_PROGRESS = "in-progress"
    STOPPING = "stopping"
    STOPPED = "stopped"
    COMPLETE = "complete"
    SCHEDULING = "scheduling"
    SCHEDULED = "scheduled"
    NOT_APPLICABLE = "not-applicable"

    __str__ = str.__str__


UpdateActionStatusUpdateActionOrStr: TypeAlias = Annotated[
    UpdateActionStatusUpdateAction | str, open_enum_validator(UpdateActionStatusUpdateAction)
]

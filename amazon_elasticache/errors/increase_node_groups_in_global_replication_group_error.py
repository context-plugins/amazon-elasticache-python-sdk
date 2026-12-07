from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IncreaseNodeGroupsInGlobalReplicationGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IncreaseNodeGroupsInGlobalReplicationGroupError:
    def map(self, status_code: int, content: bytes) -> IncreaseNodeGroupsInGlobalReplicationGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


increase_node_groups_in_global_replication_group_error_mapper: Final[
    ErrorMapper[IncreaseNodeGroupsInGlobalReplicationGroupErrorBody]
] = _IncreaseNodeGroupsInGlobalReplicationGroupError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebalanceSlotsInGlobalReplicationGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebalanceSlotsInGlobalReplicationGroupError:
    def map(self, status_code: int, content: bytes) -> RebalanceSlotsInGlobalReplicationGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


rebalance_slots_in_global_replication_group_error_mapper: Final[
    ErrorMapper[RebalanceSlotsInGlobalReplicationGroupErrorBody]
] = _RebalanceSlotsInGlobalReplicationGroupError()

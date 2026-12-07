from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IncreaseReplicaCountErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IncreaseReplicaCountError:
    def map(self, status_code: int, content: bytes) -> IncreaseReplicaCountErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


increase_replica_count_error_mapper: Final[ErrorMapper[IncreaseReplicaCountErrorBody]] = _IncreaseReplicaCountError()

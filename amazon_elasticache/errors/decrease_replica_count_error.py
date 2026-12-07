from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DecreaseReplicaCountErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DecreaseReplicaCountError:
    def map(self, status_code: int, content: bytes) -> DecreaseReplicaCountErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decrease_replica_count_error_mapper: Final[ErrorMapper[DecreaseReplicaCountErrorBody]] = _DecreaseReplicaCountError()

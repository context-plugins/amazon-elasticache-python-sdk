from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateReplicationGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateReplicationGroupError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_replication_group_error_mapper: Final[
    ErrorMapper[CreateReplicationGroupErrorBody]
] = _CreateReplicationGroupError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGlobalReplicationGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGlobalReplicationGroupError:
    def map(self, status_code: int, content: bytes) -> CreateGlobalReplicationGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_global_replication_group_error_mapper: Final[
    ErrorMapper[CreateGlobalReplicationGroupErrorBody]
] = _CreateGlobalReplicationGroupError()

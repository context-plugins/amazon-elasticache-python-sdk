from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReplicationGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReplicationGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyReplicationGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_replication_group_error_mapper: Final[
    ErrorMapper[ModifyReplicationGroupErrorBody]
] = _ModifyReplicationGroupError()

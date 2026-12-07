from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateGlobalReplicationGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateGlobalReplicationGroupError:
    def map(self, status_code: int, content: bytes) -> DisassociateGlobalReplicationGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_global_replication_group_error_mapper: Final[
    ErrorMapper[DisassociateGlobalReplicationGroupErrorBody]
] = _DisassociateGlobalReplicationGroupError()

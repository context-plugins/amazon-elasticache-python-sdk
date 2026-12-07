from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServerlessCacheSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServerlessCacheSnapshotError:
    def map(self, status_code: int, content: bytes) -> DeleteServerlessCacheSnapshotErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_serverless_cache_snapshot_error_mapper: Final[
    ErrorMapper[DeleteServerlessCacheSnapshotErrorBody]
] = _DeleteServerlessCacheSnapshotError()

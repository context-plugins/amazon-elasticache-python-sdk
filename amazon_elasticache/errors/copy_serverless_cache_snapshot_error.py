from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CopyServerlessCacheSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CopyServerlessCacheSnapshotError:
    def map(self, status_code: int, content: bytes) -> CopyServerlessCacheSnapshotErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


copy_serverless_cache_snapshot_error_mapper: Final[
    ErrorMapper[CopyServerlessCacheSnapshotErrorBody]
] = _CopyServerlessCacheSnapshotError()

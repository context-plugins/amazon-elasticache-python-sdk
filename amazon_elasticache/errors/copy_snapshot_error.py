from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CopySnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CopySnapshotError:
    def map(self, status_code: int, content: bytes) -> CopySnapshotErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


copy_snapshot_error_mapper: Final[ErrorMapper[CopySnapshotErrorBody]] = _CopySnapshotError()

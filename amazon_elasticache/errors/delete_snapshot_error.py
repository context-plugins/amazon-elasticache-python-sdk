from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSnapshotError:
    def map(self, status_code: int, content: bytes) -> DeleteSnapshotErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_snapshot_error_mapper: Final[ErrorMapper[DeleteSnapshotErrorBody]] = _DeleteSnapshotError()

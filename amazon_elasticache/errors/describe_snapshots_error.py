from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSnapshotsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSnapshotsError:
    def map(self, status_code: int, content: bytes) -> DescribeSnapshotsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_snapshots_error_mapper: Final[ErrorMapper[DescribeSnapshotsErrorBody]] = _DescribeSnapshotsError()

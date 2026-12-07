from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServerlessCacheSnapshotsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServerlessCacheSnapshotsError:
    def map(self, status_code: int, content: bytes) -> DescribeServerlessCacheSnapshotsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_serverless_cache_snapshots_error_mapper: Final[
    ErrorMapper[DescribeServerlessCacheSnapshotsErrorBody]
] = _DescribeServerlessCacheSnapshotsError()

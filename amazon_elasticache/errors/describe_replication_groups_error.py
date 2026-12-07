from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationGroupsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_groups_error_mapper: Final[
    ErrorMapper[DescribeReplicationGroupsErrorBody]
] = _DescribeReplicationGroupsError()

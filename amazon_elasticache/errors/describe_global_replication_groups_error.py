from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGlobalReplicationGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGlobalReplicationGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeGlobalReplicationGroupsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_global_replication_groups_error_mapper: Final[
    ErrorMapper[DescribeGlobalReplicationGroupsErrorBody]
] = _DescribeGlobalReplicationGroupsError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeUserGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeUserGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeUserGroupsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_user_groups_error_mapper: Final[ErrorMapper[DescribeUserGroupsErrorBody]] = _DescribeUserGroupsError()

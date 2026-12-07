from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeUsersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeUsersError:
    def map(self, status_code: int, content: bytes) -> DescribeUsersErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_users_error_mapper: Final[ErrorMapper[DescribeUsersErrorBody]] = _DescribeUsersError()

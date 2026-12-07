from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServiceUpdatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServiceUpdatesError:
    def map(self, status_code: int, content: bytes) -> DescribeServiceUpdatesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_service_updates_error_mapper: Final[
    ErrorMapper[DescribeServiceUpdatesErrorBody]
] = _DescribeServiceUpdatesError()

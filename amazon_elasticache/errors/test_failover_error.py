from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestFailoverErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestFailoverError:
    def map(self, status_code: int, content: bytes) -> TestFailoverErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_failover_error_mapper: Final[ErrorMapper[TestFailoverErrorBody]] = _TestFailoverError()

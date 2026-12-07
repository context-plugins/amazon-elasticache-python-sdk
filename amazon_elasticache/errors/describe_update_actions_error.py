from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeUpdateActionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeUpdateActionsError:
    def map(self, status_code: int, content: bytes) -> DescribeUpdateActionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_update_actions_error_mapper: Final[ErrorMapper[DescribeUpdateActionsErrorBody]] = _DescribeUpdateActionsError()

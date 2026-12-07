from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestMigrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestMigrationError:
    def map(self, status_code: int, content: bytes) -> TestMigrationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_migration_error_mapper: Final[ErrorMapper[TestMigrationErrorBody]] = _TestMigrationError()

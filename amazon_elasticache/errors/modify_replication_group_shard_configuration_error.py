from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReplicationGroupShardConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReplicationGroupShardConfigurationError:
    def map(self, status_code: int, content: bytes) -> ModifyReplicationGroupShardConfigurationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_replication_group_shard_configuration_error_mapper: Final[
    ErrorMapper[ModifyReplicationGroupShardConfigurationErrorBody]
] = _ModifyReplicationGroupShardConfigurationError()

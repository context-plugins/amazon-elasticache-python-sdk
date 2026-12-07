from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAllowedNodeTypeModificationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAllowedNodeTypeModificationsError:
    def map(self, status_code: int, content: bytes) -> ListAllowedNodeTypeModificationsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_allowed_node_type_modifications_error_mapper: Final[
    ErrorMapper[ListAllowedNodeTypeModificationsErrorBody]
] = _ListAllowedNodeTypeModificationsError()

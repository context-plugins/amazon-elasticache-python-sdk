from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthTokenUpdateStrategy(str, Enum):
    """Specifies the strategy to use to update the AUTH token. This parameter must be specified with the auth-token
    parameter. Possible values: ROTATE - default, if no update strategy is provided SET - allowed only after ROTATE
    DELETE - allowed only when transitioning to RBAC For more information, see Authenticating Users with AUTH"""

    SET = "SET"
    ROTATE = "ROTATE"
    DELETE = "DELETE"

    __str__ = str.__str__


AuthTokenUpdateStrategyOrStr: TypeAlias = Annotated[
    AuthTokenUpdateStrategy | str, open_enum_validator(AuthTokenUpdateStrategy)
]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter_name_value import ParameterNameValue, ParameterNameValueDict


class ModifyCacheParameterGroupMessage(SdkBaseModel):
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """The name of the cache parameter group to modify."""

    parameter_name_values: list[ParameterNameValue] = Field(alias="ParameterNameValues")
    """An array of parameter names and values for the parameter update. You must supply at least one parameter name and
    value; subsequent arguments are optional. A maximum of 20 parameters may be modified per request."""


class ModifyCacheParameterGroupMessageDict(TypedDict):
    cache_parameter_group_name: str
    parameter_name_values: list[ParameterNameValueDict]

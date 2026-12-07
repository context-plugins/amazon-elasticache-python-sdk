from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter_name_value import ParameterNameValue, ParameterNameValueDict


class ActionModifyCacheParameterGroupRequest(SdkBaseModel):
    action: Literal["ModifyCacheParameterGroup"] = Field(default="ModifyCacheParameterGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """The name of the cache parameter group to modify."""

    parameter_name_values: list[ParameterNameValue] = Field(alias="ParameterNameValues")
    """An array of parameter names and values for the parameter update. You must supply at least one parameter name and
    value; subsequent arguments are optional. A maximum of 20 parameters may be modified per request."""


class ActionModifyCacheParameterGroupRequestDict(TypedDict):
    action: Literal["ModifyCacheParameterGroup"]
    version: Literal["2015-02-02"]
    cache_parameter_group_name: str
    parameter_name_values: list[ParameterNameValueDict]

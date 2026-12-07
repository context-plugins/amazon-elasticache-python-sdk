from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_name_value import ParameterNameValue, ParameterNameValueDict


class ActionResetCacheParameterGroupRequest(SdkBaseModel):
    action: Literal["ResetCacheParameterGroup"] = Field(default="ResetCacheParameterGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """The name of the cache parameter group to reset."""

    reset_all_parameters: Optional[bool] = Field(default=UNSET, alias="ResetAllParameters")
    """If true, all parameters in the cache parameter group are reset to their default values. If false, only the
    parameters listed by ParameterNameValues are reset to their default values. Valid values: true | false"""

    parameter_name_values: Optional[list[ParameterNameValue]] = Field(default=UNSET, alias="ParameterNameValues")
    """An array of parameter names to reset to their default values. If ResetAllParameters is true, do not use
    ParameterNameValues. If ResetAllParameters is false, you must specify the name of at least one parameter to
    reset."""


class ActionResetCacheParameterGroupRequestDict(TypedDict):
    action: Literal["ResetCacheParameterGroup"]
    version: Literal["2015-02-02"]
    cache_parameter_group_name: str
    reset_all_parameters: NotRequired[bool]
    parameter_name_values: NotRequired[list[ParameterNameValueDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.change_type import ChangeTypeOrStr


class Parameter(SdkBaseModel):
    parameter_name: Optional[str] = Field(default=UNSET, alias="ParameterName")
    """The name of the parameter."""

    parameter_value: Optional[str] = Field(default=UNSET, alias="ParameterValue")
    """The value of the parameter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the parameter."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The source of the parameter."""

    data_type: Optional[str] = Field(default=UNSET, alias="DataType")
    """The valid data type for the parameter."""

    allowed_values: Optional[str] = Field(default=UNSET, alias="AllowedValues")
    """The valid range of values for the parameter."""

    is_modifiable: Optional[bool] = Field(default=UNSET, alias="IsModifiable")
    """Indicates whether (true) or not (false) the parameter can be modified. Some parameters have security or
    operational implications that prevent them from being changed."""

    minimum_engine_version: Optional[str] = Field(default=UNSET, alias="MinimumEngineVersion")
    """The earliest cache engine version to which the parameter can apply."""

    change_type: Optional[ChangeTypeOrStr] = Field(default=UNSET, alias="ChangeType")
    """Indicates whether a change to the parameter is applied immediately or requires a reboot for the change to be
    applied. You can force a reboot or wait until the next maintenance window's reboot. For more information, see
    Rebooting a Cluster."""


class ParameterDict(TypedDict):
    parameter_name: NotRequired[str]
    parameter_value: NotRequired[str]
    description: NotRequired[str]
    source: NotRequired[str]
    data_type: NotRequired[str]
    allowed_values: NotRequired[str]
    is_modifiable: NotRequired[bool]
    minimum_engine_version: NotRequired[str]
    change_type: NotRequired[ChangeTypeOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_node_type_specific_parameter import CacheNodeTypeSpecificParameter, CacheNodeTypeSpecificParameterDict
from .parameter import Parameter, ParameterDict


class CacheParameterGroupDetails(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of Parameter instances."""

    cache_node_type_specific_parameters: Optional[list[CacheNodeTypeSpecificParameter]] = Field(
        default=UNSET, alias="CacheNodeTypeSpecificParameters"
    )
    """A list of parameters specific to a particular cache node type. Each element in the list contains detailed
    information about one parameter."""


class CacheParameterGroupDetailsDict(TypedDict):
    marker: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    cache_node_type_specific_parameters: NotRequired[list[CacheNodeTypeSpecificParameterDict]]

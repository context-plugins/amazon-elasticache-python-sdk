from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_node_type_specific_parameter import CacheNodeTypeSpecificParameter, CacheNodeTypeSpecificParameterDict
from .parameter import Parameter, ParameterDict


class EngineDefaults(SdkBaseModel):
    cache_parameter_group_family: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupFamily")
    """Specifies the name of the cache parameter group family to which the engine default parameters apply. Valid values
    are: memcached1.4 | memcached1.5 | memcached1.6 | redis2.6 | redis2.8 | redis3.2 | redis4.0 | redis5.0 | redis6.0 |
    redis6.x | redis7"""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """Contains a list of engine default parameters."""

    cache_node_type_specific_parameters: Optional[list[CacheNodeTypeSpecificParameter]] = Field(
        default=UNSET, alias="CacheNodeTypeSpecificParameters"
    )
    """A list of parameters specific to a particular cache node type. Each element in the list contains detailed
    information about one parameter."""


class EngineDefaultsDict(TypedDict):
    cache_parameter_group_family: NotRequired[str]
    marker: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
    cache_node_type_specific_parameters: NotRequired[list[CacheNodeTypeSpecificParameterDict]]

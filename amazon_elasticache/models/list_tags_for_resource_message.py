from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceMessage(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Resource Name (ARN) of the resource for which you want the list of tags, for example
    arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster or
    arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot. For more information about ARNs, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""


class ListTagsForResourceMessageDict(TypedDict):
    resource_name: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationConfiguration(SdkBaseModel):
    topic_arn: Optional[str] = Field(default=UNSET, alias="TopicArn")
    """The Amazon Resource Name (ARN) that identifies the topic."""

    topic_status: Optional[str] = Field(default=UNSET, alias="TopicStatus")
    """The current state of the topic."""


class NotificationConfigurationDict(TypedDict):
    topic_arn: NotRequired[str]
    topic_status: NotRequired[str]

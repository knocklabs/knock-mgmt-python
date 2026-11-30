# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Environment"]


class Environment(BaseModel):
    """An environment object."""

    created_at: datetime
    """The timestamp of when the environment was created."""

    name: str
    """A human-readable name for the environment. Cannot exceed 255 characters."""

    order: int
    """The order of the environment.

    The lowest number is the first environment, the highest number is the last
    environment. The order will not always be sequential.
    """

    owner: Literal["system", "user"]
    """Who created the environment.

    `system` environments, such as Development and Production, are defined by Knock:
    they can't be deleted, and only Production can be renamed. `user` environments
    were created by you and can be renamed or deleted.
    """

    slug: str
    """A unique slug for the environment. Cannot exceed 255 characters."""

    updated_at: datetime
    """The timestamp of when the environment was last updated."""

    visibility: Literal["visible", "hidden"]
    """Whether the environment is part of the account catalog."""

    deleted_at: Optional[datetime] = None
    """The timestamp of when the environment was deleted."""

    hide_pii_data: Optional[bool] = None
    """Whether PII data is hidden from the environment.

    Read more in the
    [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).
    """

    label_color: Optional[str] = None
    """The color of the environment label to display in the dashboard."""

    last_commit_at: Optional[datetime] = None
    """The timestamp of the most-recent commit in the environment."""

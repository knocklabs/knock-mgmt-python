# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from .._models import BaseModel

__all__ = ["FeedbackCreateResponse", "Feedback"]


class Feedback(BaseModel):
    """Feedback received by Knock."""

    id: str
    """The unique identifier of the feedback."""

    created_at: datetime
    """The timestamp of when the feedback was received."""


class FeedbackCreateResponse(BaseModel):
    """Wraps the Feedback response under the `feedback` key."""

    feedback: Feedback
    """Feedback received by Knock."""

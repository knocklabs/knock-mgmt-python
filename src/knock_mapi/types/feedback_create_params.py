# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["FeedbackCreateParams", "Context"]


class FeedbackCreateParams(TypedDict, total=False):
    message: Required[str]
    """Your feedback. Must contain non-whitespace text."""

    context: Optional[Context]
    """Relevant details about the feedback, up to 64 KiB when JSON encoded.

    The listed keys are recommended and any other keys are accepted.
    """


class Context(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Relevant details about the feedback, up to 64 KiB when JSON encoded.

    The listed keys are recommended and any other keys are accepted.
    """

    actual: Optional[str]
    """What happened, including any error text."""

    expected: Optional[str]
    """What you expected to happen."""

    impact: Optional[str]
    """The time spent, retries, or workarounds used."""

    model: Optional[str]
    """The name of the model used for the task."""

    product: Optional[str]
    """The Knock product involved, such as workflows or guides."""

    task: Optional[str]
    """What you were trying to do."""

    tool: Optional[str]
    """The tool, command, or endpoint affected."""

    type: Optional[str]
    """A category such as bug, friction, or feature."""

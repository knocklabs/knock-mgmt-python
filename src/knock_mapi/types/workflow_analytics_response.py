# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .workflow_run_counts import WorkflowRunCounts
from .analytics_engagement import AnalyticsEngagement
from .analytics_message_counts import AnalyticsMessageCounts

__all__ = [
    "WorkflowAnalyticsResponse",
    "Goal",
    "GoalSeries",
    "Series",
    "SeriesMessages",
    "Step",
    "StepRuns",
    "TopLink",
    "TopLinkSeries",
    "Totals",
]


class GoalSeries(BaseModel):
    """Attributed goal completions in one interval."""

    attributed_completions: int
    """The number of attributed goal completions in the interval."""

    ending_at: datetime
    """The end of the interval."""

    starting_at: datetime
    """The start of the interval."""


class Goal(BaseModel):
    """Completions of the goal attached to the workflow that were attributed to it.

    Null when no goal is attached.
    """

    attributed_completions: int
    """The number of goal completions attributed to the workflow."""

    attribution_window_days: int
    """
    How many days after a message a goal completion can be attributed to the
    workflow.
    """

    goal_key: str
    """The key of the goal."""

    series: List[GoalSeries]
    """Attributed completions per interval, oldest first."""


class SeriesMessages(BaseModel):
    """The number of messages sent and delivered in the interval."""

    delivered: int
    """Messages delivered."""

    sent: int
    """Messages sent."""


class Series(BaseModel):
    """Counts for one interval."""

    ending_at: datetime
    """The end of the interval."""

    engagement: AnalyticsEngagement
    """Message engagement, as event counts and as approximate unique recipients."""

    messages: SeriesMessages
    """The number of messages sent and delivered in the interval."""

    runs: WorkflowRunCounts
    """The number of workflow runs triggered, and of runs that ended with each outcome.

    A run that is still in progress has no outcome yet.
    """

    starting_at: datetime
    """The start of the interval."""


class StepRuns(BaseModel):
    """The number of workflow runs that reached a step, by how the step ended."""

    errored: int
    """Runs that errored on the step."""

    halted: int
    """Runs a wait step halted, on a match or on a timeout."""

    reached: int
    """Runs that reached the step."""

    skipped: int
    """Runs that skipped the step for a reason other than an error.

    Runs whose step conditions weren't met aren't counted.
    """


class Step(BaseModel):
    """Totals for one workflow step over the range."""

    engagement: AnalyticsEngagement
    """Message engagement, as event counts and as approximate unique recipients."""

    messages: AnalyticsMessageCounts
    """The number of message status events of each kind."""

    removed: bool
    """Whether the step is no longer in the workflow's current version."""

    runs: StepRuns
    """The number of workflow runs that reached a step, by how the step ended."""

    step_ref: Optional[str] = None
    """The ref of the step. Null for a removed step whose ref can no longer be found."""


class TopLinkSeries(BaseModel):
    """Clicks on the link in one interval."""

    click_events: int
    """The number of clicks in the interval."""

    ending_at: datetime
    """The end of the interval."""

    starting_at: datetime
    """The start of the interval."""

    unique_clickers: int
    """The approximate number of distinct recipients who clicked."""


class TopLink(BaseModel):
    """Clicks on one tracked link in the messages of one workflow step."""

    click_events: int
    """The number of clicks on the link."""

    series: List[TopLinkSeries]
    """Clicks per interval, oldest first."""

    step_ref: str
    """The ref of the workflow step whose messages contained the link."""

    unique_clickers: int
    """The approximate number of distinct recipients who clicked the link."""

    url: str
    """The normalized URL of the link."""


class Totals(BaseModel):
    """Totals over the whole range."""

    engagement: AnalyticsEngagement
    """Message engagement, as event counts and as approximate unique recipients."""

    messages: AnalyticsMessageCounts
    """The number of message status events of each kind."""

    runs: WorkflowRunCounts
    """The number of workflow runs triggered, and of runs that ended with each outcome.

    A run that is still in progress has no outcome yet.
    """


class WorkflowAnalyticsResponse(BaseModel):
    """
    Run, message, engagement, link and goal analytics for one workflow in one environment over a time range.
    """

    ending_at: datetime
    """The end of the range that was counted."""

    goal: Optional[Goal] = None
    """Completions of the goal attached to the workflow that were attributed to it.

    Null when no goal is attached.
    """

    interval: Literal["day", "hour"]
    """The width of each interval in the series."""

    series: List[Series]
    """Counts per interval, oldest first.

    The range is widened to whole intervals, so the first and last intervals can
    start before `starting_at` or end after `ending_at`.
    """

    starting_at: datetime
    """The start of the range that was counted.

    Later than the requested start when the account's data retention window cut the
    range.
    """

    steps: List[Step]
    """
    Totals for each step of the workflow's current version, in workflow order,
    followed by steps that have since been removed but ran in the range.
    """

    timezone: str
    """
    The IANA timezone used to bucket the series into days and to format interval
    timestamps.
    """

    top_links: List[TopLink]
    """
    Up to 100 tracked links with the most distinct clickers in the range, most
    clicked first.
    """

    totals: Totals
    """Totals over the whole range."""

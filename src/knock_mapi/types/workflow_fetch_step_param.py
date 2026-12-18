# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

from .condition_group_param import ConditionGroupParam
from .reusable_request_settings_param import ReusableRequestSettingsParam

__all__ = ["WorkflowFetchStepParam"]


class WorkflowFetchStepParam(TypedDict, total=False):
    """A fetch function step.

    Retrieves data from an external source and merges it into the workflow's `data` scope for use in later steps. A fetch step can define its own request in `settings`, or link to a reusable request with `reusable_step_key`. Read more in the [docs](https://docs.knock.app/designing-workflows/fetch-function).
    """

    ref: Required[str]
    """The reference key of the workflow step. Must be unique per workflow."""

    settings: Required[ReusableRequestSettingsParam]
    """The HTTP request a fetch step or reusable request runs.

    A fetch step linked to a reusable request takes its request from the reusable
    request.
    """

    type: Required[Literal["http_fetch"]]
    """The type of the workflow step."""

    conditions: Optional[ConditionGroupParam]
    """A group of conditions to be evaluated."""

    description: Optional[str]
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str]
    """A name for the workflow step."""

    reusable_step_key: Optional[str]
    """The key of a reusable request in this environment for the step to link to.

    A linked step runs the reusable request's published request, so on write
    `settings.method` is still required but only `settings.data_input_values_str` is
    saved. On read, `settings` holds the reusable request's request. Omit for a
    fetch step that defines its own request.
    """

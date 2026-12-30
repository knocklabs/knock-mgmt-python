# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["APILog", "Metadata", "Request", "Response"]


class Metadata(BaseModel):
    """Details that only apply to some requests.

    Set for requests that trigger a workflow, and `null` otherwise.
    """

    workflow_run_count: int
    """The number of workflow runs the request started."""

    workflow_run_current_error_count: int
    """
    The errors across the workflow runs the request started, leaving out errors from
    failed steps that a replay replaced.
    """

    workflow_run_error_count: int
    """
    The errors across the workflow runs the request started, including errors from
    earlier executions of steps that were replayed.
    """


class Request(BaseModel):
    """The request as Knock received it."""

    body: Optional[Dict[str, object]] = None
    """The parsed request body."""

    headers: Optional[Dict[str, str]] = None
    """The headers, keyed by lowercase name.

    Credentials and other sensitive headers are replaced with `[filtered]`.
    """

    method: Optional[str] = None
    """The HTTP method."""

    path: Optional[str] = None
    """The request path."""

    path_params: Optional[Dict[str, object]] = None
    """The parameters taken from the request path."""

    query_params: Optional[Dict[str, object]] = None
    """The query string parameters."""

    url: Optional[str] = None
    """The full request URL, including the query string."""


class Response(BaseModel):
    """The response Knock sent."""

    body: Optional[object] = None
    """
    The response body, parsed as JSON when it is JSON and otherwise returned as a
    string.
    """

    headers: Optional[Dict[str, str]] = None
    """The headers, keyed by lowercase name.

    Credentials and other sensitive headers are replaced with `[filtered]`.
    """


class APILog(BaseModel):
    """A log of a request to the Knock API and the response it got.

    When the environment hides customer data from the caller, values in the request and response bodies are replaced with `[filtered]`. Large bodies are truncated when the log is written.
    """

    idempotent_replayed: bool
    """
    Whether the response was replayed from an earlier request with the same
    idempotency key.
    """

    inserted_at: datetime
    """When the request was logged."""

    metadata: Optional[Metadata] = None
    """Details that only apply to some requests.

    Set for requests that trigger a workflow, and `null` otherwise.
    """

    request: Request
    """The request as Knock received it."""

    request_id: str
    """
    The unique id of the request, returned to the caller in the `x-request-id`
    response header.
    """

    response: Response
    """The response Knock sent."""

    status_code: Optional[int] = None
    """The HTTP status code of the response."""

    idempotency_key: Optional[str] = None
    """The `idempotency-key` header the request was sent with, if any."""

    original_request_id: Optional[str] = None
    """The id of the earlier request whose response was replayed, if any."""

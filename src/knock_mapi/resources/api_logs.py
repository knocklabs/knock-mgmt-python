# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import api_log_list_params, api_log_retrieve_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncEntriesCursor, AsyncEntriesCursor
from .._base_client import AsyncPaginator, make_request_options
from ..types.api_log import APILog

__all__ = ["APILogsResource", "AsyncAPILogsResource"]


class APILogsResource(SyncAPIResource):
    """
    API logs record the requests made to the Knock API in an environment and the responses they got.
    """

    @cached_property
    def with_raw_response(self) -> APILogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return APILogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> APILogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return APILogsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        request_id: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APILog:
        """
        Returns the log of one request to the Knock API in the environment, by the
        request id returned in the request's `x-request-id` response header.

        Logs are accessible up to your account's retention policy. Customer data is
        hidden as in the list endpoint.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not request_id:
            raise ValueError(f"Expected a non-empty value for `request_id` but received {request_id!r}")
        return self._get(
            path_template("/v1/api_logs/{request_id}", request_id=request_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "branch": branch,
                        "environment": environment,
                    },
                    api_log_retrieve_params.APILogRetrieveParams,
                ),
            ),
            cast_to=APILog,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        endpoint_type: Union[
            Literal[
                "audiences",
                "bulk_operations",
                "feeds",
                "integrations",
                "messages",
                "objects",
                "preferences",
                "providers",
                "schedules",
                "tenants",
                "users",
                "workflows",
            ],
            List[
                Literal[
                    "audiences",
                    "bulk_operations",
                    "feeds",
                    "integrations",
                    "messages",
                    "objects",
                    "preferences",
                    "providers",
                    "schedules",
                    "tenants",
                    "users",
                    "workflows",
                ]
            ],
        ]
        | Omit = omit,
        environment: str | Omit = omit,
        limit: int | Omit = omit,
        path: Union[str, SequenceNotStr[str]] | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        status: Literal["succeeded", "failed"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[APILog]:
        """
        Returns the requests made to the Knock API in one environment, most recent
        first, with the response each got.

        Logs are accessible up to your account's retention policy. Key names in the
        account's log obfuscation terms are filtered when a log is written. When the
        environment hides customer data from the caller, values in request and response
        bodies are replaced with `[filtered]`.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: Only return requests logged before this RFC 3339 timestamp.

          endpoint_type: Only return requests to these groups of endpoints, named by the first segment of
              the path after `/v1`. Accepts one value or an array.

          environment: The environment slug. When omitted, the account's default environment is used.

          limit: The number of entries to fetch per page, at most 50. Defaults to 50.

          path: Only return requests to these exact paths, such as
              `/v1/workflows/new-comment/trigger`. Only workflow endpoint paths can be
              filtered on, so `endpoint_type` must be omitted or `workflows`. Accepts one
              value or an array.

          starting_at: Only return requests logged at or after this RFC 3339 timestamp.

          status: Only return requests that succeeded (status code below 400) or failed (400 or
              above).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/api_logs",
            page=SyncEntriesCursor[APILog],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "branch": branch,
                        "ending_at": ending_at,
                        "endpoint_type": endpoint_type,
                        "environment": environment,
                        "limit": limit,
                        "path": path,
                        "starting_at": starting_at,
                        "status": status,
                    },
                    api_log_list_params.APILogListParams,
                ),
            ),
            model=APILog,
        )


class AsyncAPILogsResource(AsyncAPIResource):
    """
    API logs record the requests made to the Knock API in an environment and the responses they got.
    """

    @cached_property
    def with_raw_response(self) -> AsyncAPILogsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAPILogsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAPILogsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncAPILogsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        request_id: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APILog:
        """
        Returns the log of one request to the Knock API in the environment, by the
        request id returned in the request's `x-request-id` response header.

        Logs are accessible up to your account's retention policy. Customer data is
        hidden as in the list endpoint.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not request_id:
            raise ValueError(f"Expected a non-empty value for `request_id` but received {request_id!r}")
        return await self._get(
            path_template("/v1/api_logs/{request_id}", request_id=request_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "branch": branch,
                        "environment": environment,
                    },
                    api_log_retrieve_params.APILogRetrieveParams,
                ),
            ),
            cast_to=APILog,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        endpoint_type: Union[
            Literal[
                "audiences",
                "bulk_operations",
                "feeds",
                "integrations",
                "messages",
                "objects",
                "preferences",
                "providers",
                "schedules",
                "tenants",
                "users",
                "workflows",
            ],
            List[
                Literal[
                    "audiences",
                    "bulk_operations",
                    "feeds",
                    "integrations",
                    "messages",
                    "objects",
                    "preferences",
                    "providers",
                    "schedules",
                    "tenants",
                    "users",
                    "workflows",
                ]
            ],
        ]
        | Omit = omit,
        environment: str | Omit = omit,
        limit: int | Omit = omit,
        path: Union[str, SequenceNotStr[str]] | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        status: Literal["succeeded", "failed"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[APILog, AsyncEntriesCursor[APILog]]:
        """
        Returns the requests made to the Knock API in one environment, most recent
        first, with the response each got.

        Logs are accessible up to your account's retention policy. Key names in the
        account's log obfuscation terms are filtered when a log is written. When the
        environment hides customer data from the caller, values in request and response
        bodies are replaced with `[filtered]`.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: Only return requests logged before this RFC 3339 timestamp.

          endpoint_type: Only return requests to these groups of endpoints, named by the first segment of
              the path after `/v1`. Accepts one value or an array.

          environment: The environment slug. When omitted, the account's default environment is used.

          limit: The number of entries to fetch per page, at most 50. Defaults to 50.

          path: Only return requests to these exact paths, such as
              `/v1/workflows/new-comment/trigger`. Only workflow endpoint paths can be
              filtered on, so `endpoint_type` must be omitted or `workflows`. Accepts one
              value or an array.

          starting_at: Only return requests logged at or after this RFC 3339 timestamp.

          status: Only return requests that succeeded (status code below 400) or failed (400 or
              above).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/api_logs",
            page=AsyncEntriesCursor[APILog],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "branch": branch,
                        "ending_at": ending_at,
                        "endpoint_type": endpoint_type,
                        "environment": environment,
                        "limit": limit,
                        "path": path,
                        "starting_at": starting_at,
                        "status": status,
                    },
                    api_log_list_params.APILogListParams,
                ),
            ),
            model=APILog,
        )


class APILogsResourceWithRawResponse:
    def __init__(self, api_logs: APILogsResource) -> None:
        self._api_logs = api_logs

        self.retrieve = to_raw_response_wrapper(
            api_logs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            api_logs.list,
        )


class AsyncAPILogsResourceWithRawResponse:
    def __init__(self, api_logs: AsyncAPILogsResource) -> None:
        self._api_logs = api_logs

        self.retrieve = async_to_raw_response_wrapper(
            api_logs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            api_logs.list,
        )


class APILogsResourceWithStreamingResponse:
    def __init__(self, api_logs: APILogsResource) -> None:
        self._api_logs = api_logs

        self.retrieve = to_streamed_response_wrapper(
            api_logs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            api_logs.list,
        )


class AsyncAPILogsResourceWithStreamingResponse:
    def __init__(self, api_logs: AsyncAPILogsResource) -> None:
        self._api_logs = api_logs

        self.retrieve = async_to_streamed_response_wrapper(
            api_logs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            api_logs.list,
        )

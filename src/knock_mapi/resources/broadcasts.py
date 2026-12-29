# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime

import httpx

from ..types import (
    broadcast_run_params,
    broadcast_list_params,
    broadcast_send_params,
    broadcast_cancel_params,
    broadcast_delete_params,
    broadcast_upsert_params,
    broadcast_retrieve_params,
    broadcast_validate_params,
    broadcast_analytics_params,
    broadcast_unarchive_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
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
from ..types.broadcast import Broadcast
from ..types.broadcast_run_response import BroadcastRunResponse
from ..types.broadcast_request_param import BroadcastRequestParam
from ..types.broadcast_send_response import BroadcastSendResponse
from ..types.broadcast_cancel_response import BroadcastCancelResponse
from ..types.broadcast_delete_response import BroadcastDeleteResponse
from ..types.broadcast_upsert_response import BroadcastUpsertResponse
from ..types.broadcast_validate_response import BroadcastValidateResponse
from ..types.broadcast_analytics_response import BroadcastAnalyticsResponse
from ..types.broadcast_unarchive_response import BroadcastUnarchiveResponse

__all__ = ["BroadcastsResource", "AsyncBroadcastsResource"]


class BroadcastsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BroadcastsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return BroadcastsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BroadcastsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return BroadcastsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        broadcast_key: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Broadcast:
        """
        Get a broadcast by its key in a given environment.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._get(
            path_template("/v1/broadcasts/{broadcast_key}", broadcast_key=broadcast_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "annotate": annotate,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                    },
                    broadcast_retrieve_params.BroadcastRetrieveParams,
                ),
            ),
            cast_to=Broadcast,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        annotate: bool | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[Broadcast]:
        """Returns a paginated list of broadcasts available in a given environment.

        The
        broadcasts are returned ordered by creation time (newest first).

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/broadcasts",
            page=SyncEntriesCursor[Broadcast],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "annotate": annotate,
                        "before": before,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "limit": limit,
                    },
                    broadcast_list_params.BroadcastListParams,
                ),
            ),
            model=Broadcast,
        )

    def delete(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastDeleteResponse:
        """Archives a broadcast in a given environment.

        A broadcast lives in one
        environment, so no other environment is changed.

        Archiving renames the broadcast's key, so a new broadcast can use the key. It
        also cancels a scheduled send, returning the broadcast to draft, and detaches
        its goal. A sent broadcast can be archived too. Restore it with the unarchive
        endpoint, using its original key.

        Returns a 404 when no live broadcast has the key, including when it's already
        archived.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._delete(
            path_template("/v1/broadcasts/{broadcast_key}", broadcast_key=broadcast_key),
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
                    broadcast_delete_params.BroadcastDeleteParams,
                ),
            ),
            cast_to=BroadcastDeleteResponse,
        )

    def analytics(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastAnalyticsResponse:
        """
        Returns recipient, run, message and engagement counts for one sent broadcast in
        an environment, over all of the broadcast's messages since it was sent.

        Message and engagement counts are the number of the broadcast's messages that
        reached each status. A message read twice counts once.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._get(
            path_template("/v1/broadcasts/{broadcast_key}/analytics", broadcast_key=broadcast_key),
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
                    broadcast_analytics_params.BroadcastAnalyticsParams,
                ),
            ),
            cast_to=BroadcastAnalyticsResponse,
        )

    def cancel(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastCancelResponse:
        """Cancels sending a scheduled broadcast.

        The broadcast will return to draft
        status.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._put(
            path_template("/v1/broadcasts/{broadcast_key}/cancel", broadcast_key=broadcast_key),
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
                    broadcast_cancel_params.BroadcastCancelParams,
                ),
            ),
            cast_to=BroadcastCancelResponse,
        )

    def run(
        self,
        broadcast_key: str,
        *,
        recipient: broadcast_run_params.Recipient,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        settings: broadcast_run_params.Settings | Omit = omit,
        step_id: Optional[str] | Omit = omit,
        step_ref: Optional[str] | Omit = omit,
        tenant: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastRunResponse:
        """
        Runs the current version of a broadcast for the provided recipient without
        publishing the broadcast.

        Args:
          recipient: The user to run the broadcast for.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          settings: Settings that control how the broadcast run executes.

          step_id: The id of a message-sending channel step to run on its own. Prefer `step_ref`,
              which takes priority when both are set. Guide steps, legacy in-app steps, and
              unknown ids are rejected.

          step_ref: When set, runs only the message-sending channel step with this `ref`. Takes
              priority over `step_id`. Guide steps, legacy in-app steps, and unknown refs are
              rejected.

          tenant: The tenant to associate the broadcast run with. Must not contain whitespace.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._put(
            path_template("/v1/broadcasts/{broadcast_key}/run", broadcast_key=broadcast_key),
            body=maybe_transform(
                {
                    "recipient": recipient,
                    "settings": settings,
                    "step_id": step_id,
                    "step_ref": step_ref,
                    "tenant": tenant,
                },
                broadcast_run_params.BroadcastRunParams,
            ),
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
                    broadcast_run_params.BroadcastRunParams,
                ),
            ),
            cast_to=BroadcastRunResponse,
        )

    def send(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        send_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastSendResponse:
        """
        Sends a broadcast immediately or schedules it to send at a future time.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          send_at: When to send the broadcast. If provided, the broadcast will be scheduled to send
              at this time. Must be in ISO 8601 UTC format. If not provided, the broadcast
              will be sent immediately.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._put(
            path_template("/v1/broadcasts/{broadcast_key}/send", broadcast_key=broadcast_key),
            body=maybe_transform({"send_at": send_at}, broadcast_send_params.BroadcastSendParams),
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
                    broadcast_send_params.BroadcastSendParams,
                ),
            ),
            cast_to=BroadcastSendResponse,
        )

    def unarchive(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastUnarchiveResponse:
        """Restores an archived broadcast in a given environment by its original key.

        When
        the key was archived more than once, the most recent archive is restored.

        A broadcast that was scheduled when it was archived comes back as a draft, and a
        sent broadcast stays sent.

        Returns a 404 when the key isn't archived in the environment, including when an
        earlier or concurrent request already restored it. Returns a 422 with the code
        `key_in_use` when a live broadcast uses the key.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._put(
            path_template("/v1/broadcasts/{broadcast_key}/unarchive", broadcast_key=broadcast_key),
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
                    broadcast_unarchive_params.BroadcastUnarchiveParams,
                ),
            ),
            cast_to=BroadcastUnarchiveResponse,
        )

    def upsert(
        self,
        broadcast_key: str,
        *,
        broadcast: BroadcastRequestParam,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastUpsertResponse:
        """
        Updates a broadcast of a given key, or creates a new one if it does not yet
        exist.

        Args:
          broadcast: A broadcast request for upserting a broadcast.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._put(
            path_template("/v1/broadcasts/{broadcast_key}", broadcast_key=broadcast_key),
            body=maybe_transform({"broadcast": broadcast}, broadcast_upsert_params.BroadcastUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "annotate": annotate,
                        "branch": branch,
                        "environment": environment,
                    },
                    broadcast_upsert_params.BroadcastUpsertParams,
                ),
            ),
            cast_to=BroadcastUpsertResponse,
        )

    def validate(
        self,
        broadcast_key: str,
        *,
        broadcast: BroadcastRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastValidateResponse:
        """
        Validates a broadcast payload without persisting it.

        Args:
          broadcast: A broadcast request for upserting a broadcast.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return self._put(
            path_template("/v1/broadcasts/{broadcast_key}/validate", broadcast_key=broadcast_key),
            body=maybe_transform({"broadcast": broadcast}, broadcast_validate_params.BroadcastValidateParams),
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
                    broadcast_validate_params.BroadcastValidateParams,
                ),
            ),
            cast_to=BroadcastValidateResponse,
        )


class AsyncBroadcastsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncBroadcastsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncBroadcastsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBroadcastsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncBroadcastsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        broadcast_key: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Broadcast:
        """
        Get a broadcast by its key in a given environment.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._get(
            path_template("/v1/broadcasts/{broadcast_key}", broadcast_key=broadcast_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "annotate": annotate,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                    },
                    broadcast_retrieve_params.BroadcastRetrieveParams,
                ),
            ),
            cast_to=Broadcast,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        annotate: bool | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Broadcast, AsyncEntriesCursor[Broadcast]]:
        """Returns a paginated list of broadcasts available in a given environment.

        The
        broadcasts are returned ordered by creation time (newest first).

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/broadcasts",
            page=AsyncEntriesCursor[Broadcast],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "annotate": annotate,
                        "before": before,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "limit": limit,
                    },
                    broadcast_list_params.BroadcastListParams,
                ),
            ),
            model=Broadcast,
        )

    async def delete(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastDeleteResponse:
        """Archives a broadcast in a given environment.

        A broadcast lives in one
        environment, so no other environment is changed.

        Archiving renames the broadcast's key, so a new broadcast can use the key. It
        also cancels a scheduled send, returning the broadcast to draft, and detaches
        its goal. A sent broadcast can be archived too. Restore it with the unarchive
        endpoint, using its original key.

        Returns a 404 when no live broadcast has the key, including when it's already
        archived.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._delete(
            path_template("/v1/broadcasts/{broadcast_key}", broadcast_key=broadcast_key),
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
                    broadcast_delete_params.BroadcastDeleteParams,
                ),
            ),
            cast_to=BroadcastDeleteResponse,
        )

    async def analytics(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastAnalyticsResponse:
        """
        Returns recipient, run, message and engagement counts for one sent broadcast in
        an environment, over all of the broadcast's messages since it was sent.

        Message and engagement counts are the number of the broadcast's messages that
        reached each status. A message read twice counts once.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._get(
            path_template("/v1/broadcasts/{broadcast_key}/analytics", broadcast_key=broadcast_key),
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
                    broadcast_analytics_params.BroadcastAnalyticsParams,
                ),
            ),
            cast_to=BroadcastAnalyticsResponse,
        )

    async def cancel(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastCancelResponse:
        """Cancels sending a scheduled broadcast.

        The broadcast will return to draft
        status.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._put(
            path_template("/v1/broadcasts/{broadcast_key}/cancel", broadcast_key=broadcast_key),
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
                    broadcast_cancel_params.BroadcastCancelParams,
                ),
            ),
            cast_to=BroadcastCancelResponse,
        )

    async def run(
        self,
        broadcast_key: str,
        *,
        recipient: broadcast_run_params.Recipient,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        settings: broadcast_run_params.Settings | Omit = omit,
        step_id: Optional[str] | Omit = omit,
        step_ref: Optional[str] | Omit = omit,
        tenant: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastRunResponse:
        """
        Runs the current version of a broadcast for the provided recipient without
        publishing the broadcast.

        Args:
          recipient: The user to run the broadcast for.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          settings: Settings that control how the broadcast run executes.

          step_id: The id of a message-sending channel step to run on its own. Prefer `step_ref`,
              which takes priority when both are set. Guide steps, legacy in-app steps, and
              unknown ids are rejected.

          step_ref: When set, runs only the message-sending channel step with this `ref`. Takes
              priority over `step_id`. Guide steps, legacy in-app steps, and unknown refs are
              rejected.

          tenant: The tenant to associate the broadcast run with. Must not contain whitespace.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._put(
            path_template("/v1/broadcasts/{broadcast_key}/run", broadcast_key=broadcast_key),
            body=await async_maybe_transform(
                {
                    "recipient": recipient,
                    "settings": settings,
                    "step_id": step_id,
                    "step_ref": step_ref,
                    "tenant": tenant,
                },
                broadcast_run_params.BroadcastRunParams,
            ),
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
                    broadcast_run_params.BroadcastRunParams,
                ),
            ),
            cast_to=BroadcastRunResponse,
        )

    async def send(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        send_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastSendResponse:
        """
        Sends a broadcast immediately or schedules it to send at a future time.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          send_at: When to send the broadcast. If provided, the broadcast will be scheduled to send
              at this time. Must be in ISO 8601 UTC format. If not provided, the broadcast
              will be sent immediately.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._put(
            path_template("/v1/broadcasts/{broadcast_key}/send", broadcast_key=broadcast_key),
            body=await async_maybe_transform({"send_at": send_at}, broadcast_send_params.BroadcastSendParams),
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
                    broadcast_send_params.BroadcastSendParams,
                ),
            ),
            cast_to=BroadcastSendResponse,
        )

    async def unarchive(
        self,
        broadcast_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastUnarchiveResponse:
        """Restores an archived broadcast in a given environment by its original key.

        When
        the key was archived more than once, the most recent archive is restored.

        A broadcast that was scheduled when it was archived comes back as a draft, and a
        sent broadcast stays sent.

        Returns a 404 when the key isn't archived in the environment, including when an
        earlier or concurrent request already restored it. Returns a 422 with the code
        `key_in_use` when a live broadcast uses the key.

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
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._put(
            path_template("/v1/broadcasts/{broadcast_key}/unarchive", broadcast_key=broadcast_key),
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
                    broadcast_unarchive_params.BroadcastUnarchiveParams,
                ),
            ),
            cast_to=BroadcastUnarchiveResponse,
        )

    async def upsert(
        self,
        broadcast_key: str,
        *,
        broadcast: BroadcastRequestParam,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastUpsertResponse:
        """
        Updates a broadcast of a given key, or creates a new one if it does not yet
        exist.

        Args:
          broadcast: A broadcast request for upserting a broadcast.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._put(
            path_template("/v1/broadcasts/{broadcast_key}", broadcast_key=broadcast_key),
            body=await async_maybe_transform({"broadcast": broadcast}, broadcast_upsert_params.BroadcastUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "annotate": annotate,
                        "branch": branch,
                        "environment": environment,
                    },
                    broadcast_upsert_params.BroadcastUpsertParams,
                ),
            ),
            cast_to=BroadcastUpsertResponse,
        )

    async def validate(
        self,
        broadcast_key: str,
        *,
        broadcast: BroadcastRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BroadcastValidateResponse:
        """
        Validates a broadcast payload without persisting it.

        Args:
          broadcast: A broadcast request for upserting a broadcast.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not broadcast_key:
            raise ValueError(f"Expected a non-empty value for `broadcast_key` but received {broadcast_key!r}")
        return await self._put(
            path_template("/v1/broadcasts/{broadcast_key}/validate", broadcast_key=broadcast_key),
            body=await async_maybe_transform(
                {"broadcast": broadcast}, broadcast_validate_params.BroadcastValidateParams
            ),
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
                    broadcast_validate_params.BroadcastValidateParams,
                ),
            ),
            cast_to=BroadcastValidateResponse,
        )


class BroadcastsResourceWithRawResponse:
    def __init__(self, broadcasts: BroadcastsResource) -> None:
        self._broadcasts = broadcasts

        self.retrieve = to_raw_response_wrapper(
            broadcasts.retrieve,
        )
        self.list = to_raw_response_wrapper(
            broadcasts.list,
        )
        self.delete = to_raw_response_wrapper(
            broadcasts.delete,
        )
        self.analytics = to_raw_response_wrapper(
            broadcasts.analytics,
        )
        self.cancel = to_raw_response_wrapper(
            broadcasts.cancel,
        )
        self.run = to_raw_response_wrapper(
            broadcasts.run,
        )
        self.send = to_raw_response_wrapper(
            broadcasts.send,
        )
        self.unarchive = to_raw_response_wrapper(
            broadcasts.unarchive,
        )
        self.upsert = to_raw_response_wrapper(
            broadcasts.upsert,
        )
        self.validate = to_raw_response_wrapper(
            broadcasts.validate,
        )


class AsyncBroadcastsResourceWithRawResponse:
    def __init__(self, broadcasts: AsyncBroadcastsResource) -> None:
        self._broadcasts = broadcasts

        self.retrieve = async_to_raw_response_wrapper(
            broadcasts.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            broadcasts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            broadcasts.delete,
        )
        self.analytics = async_to_raw_response_wrapper(
            broadcasts.analytics,
        )
        self.cancel = async_to_raw_response_wrapper(
            broadcasts.cancel,
        )
        self.run = async_to_raw_response_wrapper(
            broadcasts.run,
        )
        self.send = async_to_raw_response_wrapper(
            broadcasts.send,
        )
        self.unarchive = async_to_raw_response_wrapper(
            broadcasts.unarchive,
        )
        self.upsert = async_to_raw_response_wrapper(
            broadcasts.upsert,
        )
        self.validate = async_to_raw_response_wrapper(
            broadcasts.validate,
        )


class BroadcastsResourceWithStreamingResponse:
    def __init__(self, broadcasts: BroadcastsResource) -> None:
        self._broadcasts = broadcasts

        self.retrieve = to_streamed_response_wrapper(
            broadcasts.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            broadcasts.list,
        )
        self.delete = to_streamed_response_wrapper(
            broadcasts.delete,
        )
        self.analytics = to_streamed_response_wrapper(
            broadcasts.analytics,
        )
        self.cancel = to_streamed_response_wrapper(
            broadcasts.cancel,
        )
        self.run = to_streamed_response_wrapper(
            broadcasts.run,
        )
        self.send = to_streamed_response_wrapper(
            broadcasts.send,
        )
        self.unarchive = to_streamed_response_wrapper(
            broadcasts.unarchive,
        )
        self.upsert = to_streamed_response_wrapper(
            broadcasts.upsert,
        )
        self.validate = to_streamed_response_wrapper(
            broadcasts.validate,
        )


class AsyncBroadcastsResourceWithStreamingResponse:
    def __init__(self, broadcasts: AsyncBroadcastsResource) -> None:
        self._broadcasts = broadcasts

        self.retrieve = async_to_streamed_response_wrapper(
            broadcasts.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            broadcasts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            broadcasts.delete,
        )
        self.analytics = async_to_streamed_response_wrapper(
            broadcasts.analytics,
        )
        self.cancel = async_to_streamed_response_wrapper(
            broadcasts.cancel,
        )
        self.run = async_to_streamed_response_wrapper(
            broadcasts.run,
        )
        self.send = async_to_streamed_response_wrapper(
            broadcasts.send,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            broadcasts.unarchive,
        )
        self.upsert = async_to_streamed_response_wrapper(
            broadcasts.upsert,
        )
        self.validate = async_to_streamed_response_wrapper(
            broadcasts.validate,
        )

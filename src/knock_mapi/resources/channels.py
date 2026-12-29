# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import channel_list_params, channel_analytics_params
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
from ..types.channel import Channel
from ..types.channel_analytics_response import ChannelAnalyticsResponse

__all__ = ["ChannelsResource", "AsyncChannelsResource"]


class ChannelsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChannelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return ChannelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChannelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return ChannelsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        channel_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Channel:
        """Returns a channel with all environment-specific settings.

        Secret values in
        provider settings are obfuscated unless they are Liquid templates (e.g.,
        `{{ vars.api_key }}`).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return self._get(
            path_template("/v1/channels/{channel_key}", channel_key=channel_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Channel,
        )

    def list(
        self,
        *,
        id: str | Omit = omit,
        after: str | Omit = omit,
        before: str | Omit = omit,
        include: List[Literal["environment_settings"]] | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[Channel]:
        """Returns a paginated list of channels.

        Note: the list of channels is across the
        entire account, not scoped to an environment.

        Args:
          id: A channel id to filter the results by.

          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          include: Associated resources to include in the response. Accepts `environment_settings`
              to include per-environment channel configuration.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/channels",
            page=SyncEntriesCursor[Channel],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "after": after,
                        "before": before,
                        "include": include,
                        "limit": limit,
                    },
                    channel_list_params.ChannelListParams,
                ),
            ),
            model=Channel,
        )

    def analytics(
        self,
        channel_key: str,
        *,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelAnalyticsResponse:
        """
        Returns message and engagement counts for the messages sent through one channel
        in an environment over a time range.

        The range defaults to the 14 days before `ending_at`, which defaults to now, and
        can span at most 90 days. Events are counted in whole UTC hours, so the range is
        widened to the start of the hour that `starting_at` falls in and the end of the
        hour that `ending_at` falls in, or now if that's sooner. Ranges are cut to the
        account's data retention window, and the response returns the range that was
        counted.

        Message counts are the number of the channel's messages that reached each
        status. Engagement counts are the number of messages that reached each
        engagement status at least once, so a message read twice counts once.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to the start of the
              UTC day 14 days before `ending_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return self._get(
            path_template("/v1/channels/{channel_key}/analytics", channel_key=channel_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "branch": branch,
                        "ending_at": ending_at,
                        "environment": environment,
                        "starting_at": starting_at,
                    },
                    channel_analytics_params.ChannelAnalyticsParams,
                ),
            ),
            cast_to=ChannelAnalyticsResponse,
        )


class AsyncChannelsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChannelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncChannelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncChannelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncChannelsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        channel_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Channel:
        """Returns a channel with all environment-specific settings.

        Secret values in
        provider settings are obfuscated unless they are Liquid templates (e.g.,
        `{{ vars.api_key }}`).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return await self._get(
            path_template("/v1/channels/{channel_key}", channel_key=channel_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Channel,
        )

    def list(
        self,
        *,
        id: str | Omit = omit,
        after: str | Omit = omit,
        before: str | Omit = omit,
        include: List[Literal["environment_settings"]] | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Channel, AsyncEntriesCursor[Channel]]:
        """Returns a paginated list of channels.

        Note: the list of channels is across the
        entire account, not scoped to an environment.

        Args:
          id: A channel id to filter the results by.

          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          include: Associated resources to include in the response. Accepts `environment_settings`
              to include per-environment channel configuration.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/channels",
            page=AsyncEntriesCursor[Channel],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "id": id,
                        "after": after,
                        "before": before,
                        "include": include,
                        "limit": limit,
                    },
                    channel_list_params.ChannelListParams,
                ),
            ),
            model=Channel,
        )

    async def analytics(
        self,
        channel_key: str,
        *,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelAnalyticsResponse:
        """
        Returns message and engagement counts for the messages sent through one channel
        in an environment over a time range.

        The range defaults to the 14 days before `ending_at`, which defaults to now, and
        can span at most 90 days. Events are counted in whole UTC hours, so the range is
        widened to the start of the hour that `starting_at` falls in and the end of the
        hour that `ending_at` falls in, or now if that's sooner. Ranges are cut to the
        account's data retention window, and the response returns the range that was
        counted.

        Message counts are the number of the channel's messages that reached each
        status. Engagement counts are the number of messages that reached each
        engagement status at least once, so a message read twice counts once.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to the start of the
              UTC day 14 days before `ending_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return await self._get(
            path_template("/v1/channels/{channel_key}/analytics", channel_key=channel_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "branch": branch,
                        "ending_at": ending_at,
                        "environment": environment,
                        "starting_at": starting_at,
                    },
                    channel_analytics_params.ChannelAnalyticsParams,
                ),
            ),
            cast_to=ChannelAnalyticsResponse,
        )


class ChannelsResourceWithRawResponse:
    def __init__(self, channels: ChannelsResource) -> None:
        self._channels = channels

        self.retrieve = to_raw_response_wrapper(
            channels.retrieve,
        )
        self.list = to_raw_response_wrapper(
            channels.list,
        )
        self.analytics = to_raw_response_wrapper(
            channels.analytics,
        )


class AsyncChannelsResourceWithRawResponse:
    def __init__(self, channels: AsyncChannelsResource) -> None:
        self._channels = channels

        self.retrieve = async_to_raw_response_wrapper(
            channels.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            channels.list,
        )
        self.analytics = async_to_raw_response_wrapper(
            channels.analytics,
        )


class ChannelsResourceWithStreamingResponse:
    def __init__(self, channels: ChannelsResource) -> None:
        self._channels = channels

        self.retrieve = to_streamed_response_wrapper(
            channels.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            channels.list,
        )
        self.analytics = to_streamed_response_wrapper(
            channels.analytics,
        )


class AsyncChannelsResourceWithStreamingResponse:
    def __init__(self, channels: AsyncChannelsResource) -> None:
        self._channels = channels

        self.retrieve = async_to_streamed_response_wrapper(
            channels.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            channels.list,
        )
        self.analytics = async_to_streamed_response_wrapper(
            channels.analytics,
        )

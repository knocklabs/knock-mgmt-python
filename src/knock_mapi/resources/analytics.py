# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import analytics_messages_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.analytics_messages_response import AnalyticsMessagesResponse

__all__ = ["AnalyticsResource", "AsyncAnalyticsResource"]


class AnalyticsResource(SyncAPIResource):
    """
    Analytics report message counts and engagement for the resources in an environment.
    """

    @cached_property
    def with_raw_response(self) -> AnalyticsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AnalyticsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AnalyticsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AnalyticsResourceWithStreamingResponse(self)

    def messages(
        self,
        *,
        branch: str | Omit = omit,
        broadcast: Union[str, SequenceNotStr[str]] | Omit = omit,
        channel: Union[str, SequenceNotStr[str]] | Omit = omit,
        channel_type: Union[
            Literal["email", "in_app_feed", "push", "sms", "chat", "in_app_guide"],
            List[Literal["email", "in_app_feed", "push", "sms", "chat", "in_app_guide"]],
        ]
        | Omit = omit,
        delivery_status: Union[
            Literal["sent", "delivered", "delivery_attempted", "undelivered", "not_sent", "bounced"],
            List[Literal["sent", "delivered", "delivery_attempted", "undelivered", "not_sent", "bounced"]],
        ]
        | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        guide: Union[str, SequenceNotStr[str]] | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        tenant: Union[str, SequenceNotStr[str]] | Omit = omit,
        timezone: str | Omit = omit,
        workflow: Union[str, SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AnalyticsMessagesResponse:
        """
        Returns aggregate message counts for one environment over a time range, with
        totals, unique recipients and a daily series broken down by workflow, guide,
        channel, channel type, delivery status and engagement status.

        The range defaults to the 14 days before `ending_at`, which defaults to now, and
        can span at most 90 days. Messages are counted in whole days in `timezone`, so
        the range is widened to the start of the day that `starting_at` falls in and the
        end of the day that `ending_at` falls in, or now if that's sooner. Ranges are
        cut to the account's data retention window, and the response returns the range
        that was counted.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          broadcast: Only count messages from these broadcasts, by broadcast key. Can't be combined
              with `workflow`. Accepts one value or an array of up to 50.

          channel: Only count messages sent through these channels, by channel key. Archived
              channels with the key are included. Accepts one value or an array of up to 50.

          channel_type: Only count messages sent through these channel types. Accepts one value or an
              array of up to 50.

          delivery_status: Only count messages with these delivery statuses. With this filter, counts are
              of delivery status events on the day each happened, and the engagement status
              breakdown is empty. Accepts one value or an array of up to 50.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          guide: Only count messages from these guides, by guide key. Accepts one value or an
              array of up to 50.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to 14 days before
              `ending_at`.

          tenant: Only count messages sent within these tenants, by tenant id. Accepts one value
              or an array of up to 50.

          timezone: The IANA timezone used to bucket counts into days. Defaults to UTC.

          workflow: Only count messages from these workflows, by workflow key. Can't be combined
              with `broadcast`. Accepts one value or an array of up to 50.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/analytics/messages",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "branch": branch,
                        "broadcast": broadcast,
                        "channel": channel,
                        "channel_type": channel_type,
                        "delivery_status": delivery_status,
                        "ending_at": ending_at,
                        "environment": environment,
                        "guide": guide,
                        "starting_at": starting_at,
                        "tenant": tenant,
                        "timezone": timezone,
                        "workflow": workflow,
                    },
                    analytics_messages_params.AnalyticsMessagesParams,
                ),
            ),
            cast_to=AnalyticsMessagesResponse,
        )


class AsyncAnalyticsResource(AsyncAPIResource):
    """
    Analytics report message counts and engagement for the resources in an environment.
    """

    @cached_property
    def with_raw_response(self) -> AsyncAnalyticsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAnalyticsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAnalyticsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncAnalyticsResourceWithStreamingResponse(self)

    async def messages(
        self,
        *,
        branch: str | Omit = omit,
        broadcast: Union[str, SequenceNotStr[str]] | Omit = omit,
        channel: Union[str, SequenceNotStr[str]] | Omit = omit,
        channel_type: Union[
            Literal["email", "in_app_feed", "push", "sms", "chat", "in_app_guide"],
            List[Literal["email", "in_app_feed", "push", "sms", "chat", "in_app_guide"]],
        ]
        | Omit = omit,
        delivery_status: Union[
            Literal["sent", "delivered", "delivery_attempted", "undelivered", "not_sent", "bounced"],
            List[Literal["sent", "delivered", "delivery_attempted", "undelivered", "not_sent", "bounced"]],
        ]
        | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        guide: Union[str, SequenceNotStr[str]] | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        tenant: Union[str, SequenceNotStr[str]] | Omit = omit,
        timezone: str | Omit = omit,
        workflow: Union[str, SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AnalyticsMessagesResponse:
        """
        Returns aggregate message counts for one environment over a time range, with
        totals, unique recipients and a daily series broken down by workflow, guide,
        channel, channel type, delivery status and engagement status.

        The range defaults to the 14 days before `ending_at`, which defaults to now, and
        can span at most 90 days. Messages are counted in whole days in `timezone`, so
        the range is widened to the start of the day that `starting_at` falls in and the
        end of the day that `ending_at` falls in, or now if that's sooner. Ranges are
        cut to the account's data retention window, and the response returns the range
        that was counted.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          broadcast: Only count messages from these broadcasts, by broadcast key. Can't be combined
              with `workflow`. Accepts one value or an array of up to 50.

          channel: Only count messages sent through these channels, by channel key. Archived
              channels with the key are included. Accepts one value or an array of up to 50.

          channel_type: Only count messages sent through these channel types. Accepts one value or an
              array of up to 50.

          delivery_status: Only count messages with these delivery statuses. With this filter, counts are
              of delivery status events on the day each happened, and the engagement status
              breakdown is empty. Accepts one value or an array of up to 50.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          guide: Only count messages from these guides, by guide key. Accepts one value or an
              array of up to 50.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to 14 days before
              `ending_at`.

          tenant: Only count messages sent within these tenants, by tenant id. Accepts one value
              or an array of up to 50.

          timezone: The IANA timezone used to bucket counts into days. Defaults to UTC.

          workflow: Only count messages from these workflows, by workflow key. Can't be combined
              with `broadcast`. Accepts one value or an array of up to 50.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/analytics/messages",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "branch": branch,
                        "broadcast": broadcast,
                        "channel": channel,
                        "channel_type": channel_type,
                        "delivery_status": delivery_status,
                        "ending_at": ending_at,
                        "environment": environment,
                        "guide": guide,
                        "starting_at": starting_at,
                        "tenant": tenant,
                        "timezone": timezone,
                        "workflow": workflow,
                    },
                    analytics_messages_params.AnalyticsMessagesParams,
                ),
            ),
            cast_to=AnalyticsMessagesResponse,
        )


class AnalyticsResourceWithRawResponse:
    def __init__(self, analytics: AnalyticsResource) -> None:
        self._analytics = analytics

        self.messages = to_raw_response_wrapper(
            analytics.messages,
        )


class AsyncAnalyticsResourceWithRawResponse:
    def __init__(self, analytics: AsyncAnalyticsResource) -> None:
        self._analytics = analytics

        self.messages = async_to_raw_response_wrapper(
            analytics.messages,
        )


class AnalyticsResourceWithStreamingResponse:
    def __init__(self, analytics: AnalyticsResource) -> None:
        self._analytics = analytics

        self.messages = to_streamed_response_wrapper(
            analytics.messages,
        )


class AsyncAnalyticsResourceWithStreamingResponse:
    def __init__(self, analytics: AsyncAnalyticsResource) -> None:
        self._analytics = analytics

        self.messages = async_to_streamed_response_wrapper(
            analytics.messages,
        )

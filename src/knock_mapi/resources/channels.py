# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import (
    channel_list_params,
    channel_update_params,
    channel_validate_params,
    channel_analytics_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ..types.channel_request_param import ChannelRequestParam
from ..types.channel_update_response import ChannelUpdateResponse
from ..types.channel_validate_response import ChannelValidateResponse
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

        Secrets in provider
        settings are write-only and return as null, unless they are only a Liquid
        variable (e.g., `{{ vars.api_key }}`). Each environment's `provider_secrets`
        says which secrets are set.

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

    def update(
        self,
        channel_key: str,
        *,
        channel: ChannelRequestParam,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelUpdateResponse:
        """Creates or updates a channel by key.

        Channels are account-wide, so a change to
        the channel's name, description or visibility takes effect in every environment,
        without a commit. On an update, fields that are omitted or null are left
        unchanged, and an empty `description` clears it. The provider is required when
        creating a channel and can't be changed afterward.

        `environment_settings` sets the channel's settings per environment, keyed by
        environment slug. An environment that is omitted or null is left unchanged, and
        so is any field omitted from an environment's settings. `conditions: null`
        removes the environment's conditions. Environment settings aren't committed:
        they take effect in that environment, and its branches, as soon as the request
        succeeds. The request needs `channels:manage` in every environment it names. The
        Knock email channel's `from_address` is set by Knock and can't change.

        `provider_settings` sets the provider's credentials and options. Fields that are
        omitted or null are left unchanged, and an empty string clears a field. Secrets
        are write-only: reads return them as null, and `provider_secrets` says which are
        set. So a secret that isn't sent keeps its stored value, and the redacted
        placeholder `************` is refused. A secret that is only a Liquid variable,
        such as `{{ vars.api_key }}`, reads back as sent. Fields that Knock sets and
        keeps up to date, such as the Knock email channel's `allowed_emails`, are
        ignored whatever value is sent. Secrets that Knock sets, such as a Slack
        channel's `bot_token`, can only be sent as null. Knock manages the credentials
        of Knock-managed email and Slack channels, so their provider settings can't be
        set; they can be sent back as read, with secrets as null.

        The request is all or nothing: when any part is invalid, nothing is saved and
        the errors name the field, such as
        `environment_settings.production.channel_settings.from_address`. Errors never
        include the values sent.

        A new channel's provider must be one that `listChannelProviders` returns, other
        than Knock-managed email, which is set up in the dashboard. Otherwise the
        request returns a 422 with the code `provider_unavailable`.

        Args:
          channel: A request to create or update a channel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return self._put(
            path_template("/v1/channels/{channel_key}", channel_key=channel_key),
            body=maybe_transform({"channel": channel}, channel_update_params.ChannelUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelUpdateResponse,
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

    def delete(
        self,
        channel_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Archives (soft deletes) a channel by key.

        Channels are account-wide, so this
        archives the channel in every environment, and the token needs `channels:manage`
        in every environment. Workflow steps that already use the channel keep working,
        but the channel can't be chosen for new steps. An archived channel can't be
        restored, and its key can't be used for a new channel.

        Archiving a Knock-managed email channel also removes its sending domains.
        Archiving a Slack channel managed by the Knock Slack extension clears its
        credentials and detaches it from the extension, which stays installed.

        Returns a 422 with the code `channel_in_use` while a channel group includes the
        channel, and with the code `default_guide_channel` for the channel that guides
        send through.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/channels/{channel_key}", channel_key=channel_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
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
              resolved from the account's default environment.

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

    def validate(
        self,
        channel_key: str,
        *,
        channel: ChannelRequestParam,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelValidateResponse:
        """Validates a channel payload without saving it.

        Takes the same payload and checks
        the same permissions as `upsertChannel`, including every environment in
        `environment_settings`, and returns the channel as it would be saved. For a
        channel that doesn't exist yet, the `id` and timestamps in the response are
        placeholders: nothing is saved, and the channel gets new values when it's
        created.

        Args:
          channel: A request to create or update a channel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return self._put(
            path_template("/v1/channels/{channel_key}/validate", channel_key=channel_key),
            body=maybe_transform({"channel": channel}, channel_validate_params.ChannelValidateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelValidateResponse,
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

        Secrets in provider
        settings are write-only and return as null, unless they are only a Liquid
        variable (e.g., `{{ vars.api_key }}`). Each environment's `provider_secrets`
        says which secrets are set.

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

    async def update(
        self,
        channel_key: str,
        *,
        channel: ChannelRequestParam,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelUpdateResponse:
        """Creates or updates a channel by key.

        Channels are account-wide, so a change to
        the channel's name, description or visibility takes effect in every environment,
        without a commit. On an update, fields that are omitted or null are left
        unchanged, and an empty `description` clears it. The provider is required when
        creating a channel and can't be changed afterward.

        `environment_settings` sets the channel's settings per environment, keyed by
        environment slug. An environment that is omitted or null is left unchanged, and
        so is any field omitted from an environment's settings. `conditions: null`
        removes the environment's conditions. Environment settings aren't committed:
        they take effect in that environment, and its branches, as soon as the request
        succeeds. The request needs `channels:manage` in every environment it names. The
        Knock email channel's `from_address` is set by Knock and can't change.

        `provider_settings` sets the provider's credentials and options. Fields that are
        omitted or null are left unchanged, and an empty string clears a field. Secrets
        are write-only: reads return them as null, and `provider_secrets` says which are
        set. So a secret that isn't sent keeps its stored value, and the redacted
        placeholder `************` is refused. A secret that is only a Liquid variable,
        such as `{{ vars.api_key }}`, reads back as sent. Fields that Knock sets and
        keeps up to date, such as the Knock email channel's `allowed_emails`, are
        ignored whatever value is sent. Secrets that Knock sets, such as a Slack
        channel's `bot_token`, can only be sent as null. Knock manages the credentials
        of Knock-managed email and Slack channels, so their provider settings can't be
        set; they can be sent back as read, with secrets as null.

        The request is all or nothing: when any part is invalid, nothing is saved and
        the errors name the field, such as
        `environment_settings.production.channel_settings.from_address`. Errors never
        include the values sent.

        A new channel's provider must be one that `listChannelProviders` returns, other
        than Knock-managed email, which is set up in the dashboard. Otherwise the
        request returns a 422 with the code `provider_unavailable`.

        Args:
          channel: A request to create or update a channel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return await self._put(
            path_template("/v1/channels/{channel_key}", channel_key=channel_key),
            body=await async_maybe_transform({"channel": channel}, channel_update_params.ChannelUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelUpdateResponse,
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

    async def delete(
        self,
        channel_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Archives (soft deletes) a channel by key.

        Channels are account-wide, so this
        archives the channel in every environment, and the token needs `channels:manage`
        in every environment. Workflow steps that already use the channel keep working,
        but the channel can't be chosen for new steps. An archived channel can't be
        restored, and its key can't be used for a new channel.

        Archiving a Knock-managed email channel also removes its sending domains.
        Archiving a Slack channel managed by the Knock Slack extension clears its
        credentials and detaches it from the extension, which stays installed.

        Returns a 422 with the code `channel_in_use` while a channel group includes the
        channel, and with the code `default_guide_channel` for the channel that guides
        send through.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/channels/{channel_key}", channel_key=channel_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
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
              resolved from the account's default environment.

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

    async def validate(
        self,
        channel_key: str,
        *,
        channel: ChannelRequestParam,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelValidateResponse:
        """Validates a channel payload without saving it.

        Takes the same payload and checks
        the same permissions as `upsertChannel`, including every environment in
        `environment_settings`, and returns the channel as it would be saved. For a
        channel that doesn't exist yet, the `id` and timestamps in the response are
        placeholders: nothing is saved, and the channel gets new values when it's
        created.

        Args:
          channel: A request to create or update a channel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not channel_key:
            raise ValueError(f"Expected a non-empty value for `channel_key` but received {channel_key!r}")
        return await self._put(
            path_template("/v1/channels/{channel_key}/validate", channel_key=channel_key),
            body=await async_maybe_transform({"channel": channel}, channel_validate_params.ChannelValidateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelValidateResponse,
        )


class ChannelsResourceWithRawResponse:
    def __init__(self, channels: ChannelsResource) -> None:
        self._channels = channels

        self.retrieve = to_raw_response_wrapper(
            channels.retrieve,
        )
        self.update = to_raw_response_wrapper(
            channels.update,
        )
        self.list = to_raw_response_wrapper(
            channels.list,
        )
        self.delete = to_raw_response_wrapper(
            channels.delete,
        )
        self.analytics = to_raw_response_wrapper(
            channels.analytics,
        )
        self.validate = to_raw_response_wrapper(
            channels.validate,
        )


class AsyncChannelsResourceWithRawResponse:
    def __init__(self, channels: AsyncChannelsResource) -> None:
        self._channels = channels

        self.retrieve = async_to_raw_response_wrapper(
            channels.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            channels.update,
        )
        self.list = async_to_raw_response_wrapper(
            channels.list,
        )
        self.delete = async_to_raw_response_wrapper(
            channels.delete,
        )
        self.analytics = async_to_raw_response_wrapper(
            channels.analytics,
        )
        self.validate = async_to_raw_response_wrapper(
            channels.validate,
        )


class ChannelsResourceWithStreamingResponse:
    def __init__(self, channels: ChannelsResource) -> None:
        self._channels = channels

        self.retrieve = to_streamed_response_wrapper(
            channels.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            channels.update,
        )
        self.list = to_streamed_response_wrapper(
            channels.list,
        )
        self.delete = to_streamed_response_wrapper(
            channels.delete,
        )
        self.analytics = to_streamed_response_wrapper(
            channels.analytics,
        )
        self.validate = to_streamed_response_wrapper(
            channels.validate,
        )


class AsyncChannelsResourceWithStreamingResponse:
    def __init__(self, channels: AsyncChannelsResource) -> None:
        self._channels = channels

        self.retrieve = async_to_streamed_response_wrapper(
            channels.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            channels.update,
        )
        self.list = async_to_streamed_response_wrapper(
            channels.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            channels.delete,
        )
        self.analytics = async_to_streamed_response_wrapper(
            channels.analytics,
        )
        self.validate = async_to_streamed_response_wrapper(
            channels.validate,
        )

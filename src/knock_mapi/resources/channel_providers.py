# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from .._types import Body, Query, Headers, NotGiven, not_given
from .._utils import path_template
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.channel_provider import ChannelProvider
from ..types.channel_provider_list_response import ChannelProviderListResponse

__all__ = ["ChannelProvidersResource", "AsyncChannelProvidersResource"]


class ChannelProvidersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChannelProvidersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return ChannelProvidersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChannelProvidersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return ChannelProvidersResourceWithStreamingResponse(self)

    def retrieve(
        self,
        provider_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelProvider:
        """Returns a channel provider with the settings it takes.

        This includes providers
        that existing channels use but new channels can't, which `listChannelProviders`
        leaves out. Settings marked `secret` are write-only: a channel's secret values
        are never returned.

        Returns a 404 when no provider has the id, or when the provider isn't enabled
        for the account.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return self._get(
            path_template("/v1/channel_providers/{provider_id}", provider_id=provider_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelProvider,
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelProviderListResponse:
        """
        Returns the providers available for creating channels, with the settings each
        provider takes. Providers that existing channels use but new channels can't are
        left out; get them with `getChannelProvider`. Settings marked `secret` are
        write-only: a channel's secret values are never returned.

        Some providers require more settings depending on another setting's value, such
        as the certificate or token fields for APNs' `auth_scheme`. Those are checked
        when the channel's settings are saved.
        """
        return self._get(
            "/v1/channel_providers",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelProviderListResponse,
        )


class AsyncChannelProvidersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChannelProvidersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncChannelProvidersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncChannelProvidersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncChannelProvidersResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        provider_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelProvider:
        """Returns a channel provider with the settings it takes.

        This includes providers
        that existing channels use but new channels can't, which `listChannelProviders`
        leaves out. Settings marked `secret` are write-only: a channel's secret values
        are never returned.

        Returns a 404 when no provider has the id, or when the provider isn't enabled
        for the account.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return await self._get(
            path_template("/v1/channel_providers/{provider_id}", provider_id=provider_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelProvider,
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChannelProviderListResponse:
        """
        Returns the providers available for creating channels, with the settings each
        provider takes. Providers that existing channels use but new channels can't are
        left out; get them with `getChannelProvider`. Settings marked `secret` are
        write-only: a channel's secret values are never returned.

        Some providers require more settings depending on another setting's value, such
        as the certificate or token fields for APNs' `auth_scheme`. Those are checked
        when the channel's settings are saved.
        """
        return await self._get(
            "/v1/channel_providers",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChannelProviderListResponse,
        )


class ChannelProvidersResourceWithRawResponse:
    def __init__(self, channel_providers: ChannelProvidersResource) -> None:
        self._channel_providers = channel_providers

        self.retrieve = to_raw_response_wrapper(
            channel_providers.retrieve,
        )
        self.list = to_raw_response_wrapper(
            channel_providers.list,
        )


class AsyncChannelProvidersResourceWithRawResponse:
    def __init__(self, channel_providers: AsyncChannelProvidersResource) -> None:
        self._channel_providers = channel_providers

        self.retrieve = async_to_raw_response_wrapper(
            channel_providers.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            channel_providers.list,
        )


class ChannelProvidersResourceWithStreamingResponse:
    def __init__(self, channel_providers: ChannelProvidersResource) -> None:
        self._channel_providers = channel_providers

        self.retrieve = to_streamed_response_wrapper(
            channel_providers.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            channel_providers.list,
        )


class AsyncChannelProvidersResourceWithStreamingResponse:
    def __init__(self, channel_providers: AsyncChannelProvidersResource) -> None:
        self._channel_providers = channel_providers

        self.retrieve = async_to_streamed_response_wrapper(
            channel_providers.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            channel_providers.list,
        )

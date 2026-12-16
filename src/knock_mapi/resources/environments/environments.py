# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ...types import environment_list_params, environment_create_params, environment_update_params
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from .defaults import (
    DefaultsResource,
    AsyncDefaultsResource,
    DefaultsResourceWithRawResponse,
    AsyncDefaultsResourceWithRawResponse,
    DefaultsResourceWithStreamingResponse,
    AsyncDefaultsResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncEntriesCursor, AsyncEntriesCursor
from ..._base_client import AsyncPaginator, make_request_options
from ...types.environment import Environment

__all__ = ["EnvironmentsResource", "AsyncEnvironmentsResource"]


class EnvironmentsResource(SyncAPIResource):
    """
    Environments are isolated instances of your account that map to your infrastructure.
    """

    @cached_property
    def defaults(self) -> DefaultsResource:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        return DefaultsResource(self._client)

    @cached_property
    def with_raw_response(self) -> EnvironmentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return EnvironmentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EnvironmentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return EnvironmentsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        hide_pii_data: bool | Omit = omit,
        label_color: Optional[str] | Omit = omit,
        preceding_environment: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Environment:
        """Creates an environment.

        The slug is derived from the `name`. Without
        `preceding_environment`, the environment is placed just before Production.
        Creating an environment also creates its public and secret API keys and copies
        the project's variables, channel and source settings, and preference center into
        it. Everything committed in the preceding environment is then promoted into it
        asynchronously, so its content may not be available as soon as this request
        returns. Requires environments to be enabled on the account.

        Args:
          name: A human-readable name for the environment. The environment's slug is derived
              from it and must be unique in the project.

          hide_pii_data: Whether to hide PII data in the dashboard for the environment. Read more in the
              [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).

          label_color: A 3- or 6-digit hex color code for the environment label in the dashboard. A
              color is picked at random when omitted.

          preceding_environment: The slug of the environment the new environment comes directly after. Cannot be
              the last environment (Production). Defaults to the environment just before
              Production.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/environments",
            body=maybe_transform(
                {
                    "name": name,
                    "hide_pii_data": hide_pii_data,
                    "label_color": label_color,
                    "preceding_environment": preceding_environment,
                },
                environment_create_params.EnvironmentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Environment,
        )

    def retrieve(
        self,
        environment_slug: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Environment:
        """
        Returns a single environment by the `environment_slug`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not environment_slug:
            raise ValueError(f"Expected a non-empty value for `environment_slug` but received {environment_slug!r}")
        return self._get(
            path_template("/v1/environments/{environment_slug}", environment_slug=environment_slug),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Environment,
        )

    def update(
        self,
        environment_slug: str,
        *,
        hide_pii_data: bool | Omit = omit,
        label_color: str | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Environment:
        """Updates an environment.

        Omitted fields are left unchanged, and at least one
        field is required. What can change depends on the environment's `owner`.
        Environments you create (`user`) can change `name`, `label_color` and
        `hide_pii_data`. Renaming one also changes its slug, and the response holds the
        new slug. Later requests must use the new slug, and permission groups that
        reference the environment are updated to match. Production can change its
        `name`, but its slug stays `production`. Other Knock-defined environments, such
        as Development, can only change `label_color` and `hide_pii_data`. Sending them
        a `name` other than their current one returns an error.

        Args:
          hide_pii_data: Whether to hide PII data in the dashboard for the environment. Read more in the
              [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).

          label_color: A 3- or 6-digit hex color code for the environment label in the dashboard.

          name: A new name for the environment. Renaming an environment you created also changes
              its slug. Production keeps its slug. Other Knock-defined environments can't be
              renamed, and a name other than their current one returns an error.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not environment_slug:
            raise ValueError(f"Expected a non-empty value for `environment_slug` but received {environment_slug!r}")
        return self._put(
            path_template("/v1/environments/{environment_slug}", environment_slug=environment_slug),
            body=maybe_transform(
                {
                    "hide_pii_data": hide_pii_data,
                    "label_color": label_color,
                    "name": name,
                },
                environment_update_params.EnvironmentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Environment,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[Environment]:
        """
        Returns a paginated list of visible environments in catalog order.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/environments",
            page=SyncEntriesCursor[Environment],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "limit": limit,
                    },
                    environment_list_params.EnvironmentListParams,
                ),
            ),
            model=Environment,
        )

    def delete(
        self,
        environment_slug: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes an environment you created (`owner` is `user`).

        Every API key in the
        environment is revoked first, so any integration still using those keys stops
        working. All of the environment's branches will be deleted. A deleted
        environment and its branches can't be restored from the API or the dashboard.
        Knock-defined environments, such as Development and Production, can't be
        deleted. To delete an individual branch, use the delete branch endpoint.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not environment_slug:
            raise ValueError(f"Expected a non-empty value for `environment_slug` but received {environment_slug!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/environments/{environment_slug}", environment_slug=environment_slug),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncEnvironmentsResource(AsyncAPIResource):
    """
    Environments are isolated instances of your account that map to your infrastructure.
    """

    @cached_property
    def defaults(self) -> AsyncDefaultsResource:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        return AsyncDefaultsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncEnvironmentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEnvironmentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEnvironmentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncEnvironmentsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        hide_pii_data: bool | Omit = omit,
        label_color: Optional[str] | Omit = omit,
        preceding_environment: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Environment:
        """Creates an environment.

        The slug is derived from the `name`. Without
        `preceding_environment`, the environment is placed just before Production.
        Creating an environment also creates its public and secret API keys and copies
        the project's variables, channel and source settings, and preference center into
        it. Everything committed in the preceding environment is then promoted into it
        asynchronously, so its content may not be available as soon as this request
        returns. Requires environments to be enabled on the account.

        Args:
          name: A human-readable name for the environment. The environment's slug is derived
              from it and must be unique in the project.

          hide_pii_data: Whether to hide PII data in the dashboard for the environment. Read more in the
              [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).

          label_color: A 3- or 6-digit hex color code for the environment label in the dashboard. A
              color is picked at random when omitted.

          preceding_environment: The slug of the environment the new environment comes directly after. Cannot be
              the last environment (Production). Defaults to the environment just before
              Production.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/environments",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "hide_pii_data": hide_pii_data,
                    "label_color": label_color,
                    "preceding_environment": preceding_environment,
                },
                environment_create_params.EnvironmentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Environment,
        )

    async def retrieve(
        self,
        environment_slug: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Environment:
        """
        Returns a single environment by the `environment_slug`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not environment_slug:
            raise ValueError(f"Expected a non-empty value for `environment_slug` but received {environment_slug!r}")
        return await self._get(
            path_template("/v1/environments/{environment_slug}", environment_slug=environment_slug),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Environment,
        )

    async def update(
        self,
        environment_slug: str,
        *,
        hide_pii_data: bool | Omit = omit,
        label_color: str | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Environment:
        """Updates an environment.

        Omitted fields are left unchanged, and at least one
        field is required. What can change depends on the environment's `owner`.
        Environments you create (`user`) can change `name`, `label_color` and
        `hide_pii_data`. Renaming one also changes its slug, and the response holds the
        new slug. Later requests must use the new slug, and permission groups that
        reference the environment are updated to match. Production can change its
        `name`, but its slug stays `production`. Other Knock-defined environments, such
        as Development, can only change `label_color` and `hide_pii_data`. Sending them
        a `name` other than their current one returns an error.

        Args:
          hide_pii_data: Whether to hide PII data in the dashboard for the environment. Read more in the
              [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).

          label_color: A 3- or 6-digit hex color code for the environment label in the dashboard.

          name: A new name for the environment. Renaming an environment you created also changes
              its slug. Production keeps its slug. Other Knock-defined environments can't be
              renamed, and a name other than their current one returns an error.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not environment_slug:
            raise ValueError(f"Expected a non-empty value for `environment_slug` but received {environment_slug!r}")
        return await self._put(
            path_template("/v1/environments/{environment_slug}", environment_slug=environment_slug),
            body=await async_maybe_transform(
                {
                    "hide_pii_data": hide_pii_data,
                    "label_color": label_color,
                    "name": name,
                },
                environment_update_params.EnvironmentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Environment,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Environment, AsyncEntriesCursor[Environment]]:
        """
        Returns a paginated list of visible environments in catalog order.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/environments",
            page=AsyncEntriesCursor[Environment],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "limit": limit,
                    },
                    environment_list_params.EnvironmentListParams,
                ),
            ),
            model=Environment,
        )

    async def delete(
        self,
        environment_slug: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes an environment you created (`owner` is `user`).

        Every API key in the
        environment is revoked first, so any integration still using those keys stops
        working. All of the environment's branches will be deleted. A deleted
        environment and its branches can't be restored from the API or the dashboard.
        Knock-defined environments, such as Development and Production, can't be
        deleted. To delete an individual branch, use the delete branch endpoint.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not environment_slug:
            raise ValueError(f"Expected a non-empty value for `environment_slug` but received {environment_slug!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/environments/{environment_slug}", environment_slug=environment_slug),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class EnvironmentsResourceWithRawResponse:
    def __init__(self, environments: EnvironmentsResource) -> None:
        self._environments = environments

        self.create = to_raw_response_wrapper(
            environments.create,
        )
        self.retrieve = to_raw_response_wrapper(
            environments.retrieve,
        )
        self.update = to_raw_response_wrapper(
            environments.update,
        )
        self.list = to_raw_response_wrapper(
            environments.list,
        )
        self.delete = to_raw_response_wrapper(
            environments.delete,
        )

    @cached_property
    def defaults(self) -> DefaultsResourceWithRawResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        return DefaultsResourceWithRawResponse(self._environments.defaults)


class AsyncEnvironmentsResourceWithRawResponse:
    def __init__(self, environments: AsyncEnvironmentsResource) -> None:
        self._environments = environments

        self.create = async_to_raw_response_wrapper(
            environments.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            environments.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            environments.update,
        )
        self.list = async_to_raw_response_wrapper(
            environments.list,
        )
        self.delete = async_to_raw_response_wrapper(
            environments.delete,
        )

    @cached_property
    def defaults(self) -> AsyncDefaultsResourceWithRawResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        return AsyncDefaultsResourceWithRawResponse(self._environments.defaults)


class EnvironmentsResourceWithStreamingResponse:
    def __init__(self, environments: EnvironmentsResource) -> None:
        self._environments = environments

        self.create = to_streamed_response_wrapper(
            environments.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            environments.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            environments.update,
        )
        self.list = to_streamed_response_wrapper(
            environments.list,
        )
        self.delete = to_streamed_response_wrapper(
            environments.delete,
        )

    @cached_property
    def defaults(self) -> DefaultsResourceWithStreamingResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        return DefaultsResourceWithStreamingResponse(self._environments.defaults)


class AsyncEnvironmentsResourceWithStreamingResponse:
    def __init__(self, environments: AsyncEnvironmentsResource) -> None:
        self._environments = environments

        self.create = async_to_streamed_response_wrapper(
            environments.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            environments.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            environments.update,
        )
        self.list = async_to_streamed_response_wrapper(
            environments.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            environments.delete,
        )

    @cached_property
    def defaults(self) -> AsyncDefaultsResourceWithStreamingResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        return AsyncDefaultsResourceWithStreamingResponse(self._environments.defaults)

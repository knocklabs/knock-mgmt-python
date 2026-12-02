# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import guide_group_list_params, guide_group_update_params, guide_group_retrieve_params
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
from .._base_client import make_request_options
from ..types.guide_group import GuideGroup
from ..types.guide_group_list_response import GuideGroupListResponse
from ..types.guide_group_update_response import GuideGroupUpdateResponse

__all__ = ["GuideGroupsResource", "AsyncGuideGroupsResource"]


class GuideGroupsResource(SyncAPIResource):
    """
    Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
    """

    @cached_property
    def with_raw_response(self) -> GuideGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return GuideGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GuideGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return GuideGroupsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        guide_group_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideGroup:
        """Returns a guide group by its key.

        The display sequence lists every guide in the
        environment that isn't archived. Returns a 404 for any key other than `default`.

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
        if not guide_group_key:
            raise ValueError(f"Expected a non-empty value for `guide_group_key` but received {guide_group_key!r}")
        return self._get(
            path_template("/v1/guide_groups/{guide_group_key}", guide_group_key=guide_group_key),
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
                    guide_group_retrieve_params.GuideGroupRetrieveParams,
                ),
            ),
            cast_to=GuideGroup,
        )

    def update(
        self,
        guide_group_key: str,
        *,
        guide_group: guide_group_update_params.GuideGroup,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideGroupUpdateResponse:
        """
        Updates a guide group's display interval, preview URL, and display sequence.
        Every field is optional, and a field left out stays as it is. Pass null to clear
        the display interval or the preview URL.

        The display sequence replaces the whole order and needs both lists. Each key
        must name a guide in the environment that isn't archived, and may appear only
        once. Guides left out keep their relative order and go to the back as throttled.

        The change applies to the environment immediately, including production. It is
        not committed or promoted. Nothing changes when any field is invalid. Returns a
        404 for any key other than `default`.

        Args:
          guide_group: The guide group fields to change. Every field is optional, and a field left out
              stays as it is.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_group_key:
            raise ValueError(f"Expected a non-empty value for `guide_group_key` but received {guide_group_key!r}")
        return self._put(
            path_template("/v1/guide_groups/{guide_group_key}", guide_group_key=guide_group_key),
            body=maybe_transform({"guide_group": guide_group}, guide_group_update_params.GuideGroupUpdateParams),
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
                    guide_group_update_params.GuideGroupUpdateParams,
                ),
            ),
            cast_to=GuideGroupUpdateResponse,
        )

    def list(
        self,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideGroupListResponse:
        """Returns the guide groups in a given environment.

        Each environment has one group,
        with the key `default`.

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
        return self._get(
            "/v1/guide_groups",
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
                    guide_group_list_params.GuideGroupListParams,
                ),
            ),
            cast_to=GuideGroupListResponse,
        )


class AsyncGuideGroupsResource(AsyncAPIResource):
    """
    Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
    """

    @cached_property
    def with_raw_response(self) -> AsyncGuideGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGuideGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGuideGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncGuideGroupsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        guide_group_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideGroup:
        """Returns a guide group by its key.

        The display sequence lists every guide in the
        environment that isn't archived. Returns a 404 for any key other than `default`.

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
        if not guide_group_key:
            raise ValueError(f"Expected a non-empty value for `guide_group_key` but received {guide_group_key!r}")
        return await self._get(
            path_template("/v1/guide_groups/{guide_group_key}", guide_group_key=guide_group_key),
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
                    guide_group_retrieve_params.GuideGroupRetrieveParams,
                ),
            ),
            cast_to=GuideGroup,
        )

    async def update(
        self,
        guide_group_key: str,
        *,
        guide_group: guide_group_update_params.GuideGroup,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideGroupUpdateResponse:
        """
        Updates a guide group's display interval, preview URL, and display sequence.
        Every field is optional, and a field left out stays as it is. Pass null to clear
        the display interval or the preview URL.

        The display sequence replaces the whole order and needs both lists. Each key
        must name a guide in the environment that isn't archived, and may appear only
        once. Guides left out keep their relative order and go to the back as throttled.

        The change applies to the environment immediately, including production. It is
        not committed or promoted. Nothing changes when any field is invalid. Returns a
        404 for any key other than `default`.

        Args:
          guide_group: The guide group fields to change. Every field is optional, and a field left out
              stays as it is.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_group_key:
            raise ValueError(f"Expected a non-empty value for `guide_group_key` but received {guide_group_key!r}")
        return await self._put(
            path_template("/v1/guide_groups/{guide_group_key}", guide_group_key=guide_group_key),
            body=await async_maybe_transform(
                {"guide_group": guide_group}, guide_group_update_params.GuideGroupUpdateParams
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
                    guide_group_update_params.GuideGroupUpdateParams,
                ),
            ),
            cast_to=GuideGroupUpdateResponse,
        )

    async def list(
        self,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideGroupListResponse:
        """Returns the guide groups in a given environment.

        Each environment has one group,
        with the key `default`.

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
        return await self._get(
            "/v1/guide_groups",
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
                    guide_group_list_params.GuideGroupListParams,
                ),
            ),
            cast_to=GuideGroupListResponse,
        )


class GuideGroupsResourceWithRawResponse:
    def __init__(self, guide_groups: GuideGroupsResource) -> None:
        self._guide_groups = guide_groups

        self.retrieve = to_raw_response_wrapper(
            guide_groups.retrieve,
        )
        self.update = to_raw_response_wrapper(
            guide_groups.update,
        )
        self.list = to_raw_response_wrapper(
            guide_groups.list,
        )


class AsyncGuideGroupsResourceWithRawResponse:
    def __init__(self, guide_groups: AsyncGuideGroupsResource) -> None:
        self._guide_groups = guide_groups

        self.retrieve = async_to_raw_response_wrapper(
            guide_groups.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            guide_groups.update,
        )
        self.list = async_to_raw_response_wrapper(
            guide_groups.list,
        )


class GuideGroupsResourceWithStreamingResponse:
    def __init__(self, guide_groups: GuideGroupsResource) -> None:
        self._guide_groups = guide_groups

        self.retrieve = to_streamed_response_wrapper(
            guide_groups.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            guide_groups.update,
        )
        self.list = to_streamed_response_wrapper(
            guide_groups.list,
        )


class AsyncGuideGroupsResourceWithStreamingResponse:
    def __init__(self, guide_groups: AsyncGuideGroupsResource) -> None:
        self._guide_groups = guide_groups

        self.retrieve = async_to_streamed_response_wrapper(
            guide_groups.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            guide_groups.update,
        )
        self.list = async_to_streamed_response_wrapper(
            guide_groups.list,
        )

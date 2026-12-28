# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import signing_key_list_params, signing_key_create_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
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
from ..types.signing_key import SigningKey

__all__ = ["SigningKeysResource", "AsyncSigningKeysResource"]


class SigningKeysResource(SyncAPIResource):
    """
    Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
    """

    @cached_property
    def with_raw_response(self) -> SigningKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return SigningKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SigningKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return SigningKeysResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        environment: str,
        public_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SigningKey:
        """Creates a signing key for a given environment.

        By default, Knock generates it,
        and the response includes the `private_key`, which is only returned once. To
        keep the private key out of Knock, generate the key pair yourself and send its
        `public_key`. The response then has no `private_key`. Creating a signing key
        replaces the environment's existing one. User tokens signed with the previous
        private key may stop being accepted, or may keep working for a while. If a
        private key has leaked, contact support to fully revoke it. The new key takes
        effect asynchronously, so tokens signed with it may be rejected for a short time
        after this request returns. The `environment` is required, and signing keys
        can't be created on a branch.

        Args:
          environment: The slug of the environment to create the signing key in.

          public_key: The public key of a key pair you generated, PEM-encoded with a
              `BEGIN PUBLIC KEY` header. It must be an RSA key of 2048 to 4096 bits with the
              public exponent 65537, and it can't already be in use by an environment in your
              account. Use a separate key pair for each environment, and never reuse one you
              have replaced, because user tokens signed with it may still be accepted in its
              previous environment. When omitted, Knock generates the key pair.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/signing_keys",
            body=maybe_transform({"public_key": public_key}, signing_key_create_params.SigningKeyCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, signing_key_create_params.SigningKeyCreateParams),
            ),
            cast_to=SigningKey,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        environment: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[SigningKey]:
        """Returns a paginated list of signing keys for a given environment.

        An environment
        has at most one signing key. The private key is never included.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          environment: The environment slug. When omitted, the account's default environment is used.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/signing_keys",
            page=SyncEntriesCursor[SigningKey],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "environment": environment,
                        "limit": limit,
                    },
                    signing_key_list_params.SigningKeyListParams,
                ),
            ),
            model=SigningKey,
        )


class AsyncSigningKeysResource(AsyncAPIResource):
    """
    Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSigningKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSigningKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSigningKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncSigningKeysResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        environment: str,
        public_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SigningKey:
        """Creates a signing key for a given environment.

        By default, Knock generates it,
        and the response includes the `private_key`, which is only returned once. To
        keep the private key out of Knock, generate the key pair yourself and send its
        `public_key`. The response then has no `private_key`. Creating a signing key
        replaces the environment's existing one. User tokens signed with the previous
        private key may stop being accepted, or may keep working for a while. If a
        private key has leaked, contact support to fully revoke it. The new key takes
        effect asynchronously, so tokens signed with it may be rejected for a short time
        after this request returns. The `environment` is required, and signing keys
        can't be created on a branch.

        Args:
          environment: The slug of the environment to create the signing key in.

          public_key: The public key of a key pair you generated, PEM-encoded with a
              `BEGIN PUBLIC KEY` header. It must be an RSA key of 2048 to 4096 bits with the
              public exponent 65537, and it can't already be in use by an environment in your
              account. Use a separate key pair for each environment, and never reuse one you
              have replaced, because user tokens signed with it may still be accepted in its
              previous environment. When omitted, Knock generates the key pair.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/signing_keys",
            body=await async_maybe_transform(
                {"public_key": public_key}, signing_key_create_params.SigningKeyCreateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, signing_key_create_params.SigningKeyCreateParams
                ),
            ),
            cast_to=SigningKey,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        environment: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SigningKey, AsyncEntriesCursor[SigningKey]]:
        """Returns a paginated list of signing keys for a given environment.

        An environment
        has at most one signing key. The private key is never included.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          environment: The environment slug. When omitted, the account's default environment is used.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/signing_keys",
            page=AsyncEntriesCursor[SigningKey],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "environment": environment,
                        "limit": limit,
                    },
                    signing_key_list_params.SigningKeyListParams,
                ),
            ),
            model=SigningKey,
        )


class SigningKeysResourceWithRawResponse:
    def __init__(self, signing_keys: SigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = to_raw_response_wrapper(
            signing_keys.create,
        )
        self.list = to_raw_response_wrapper(
            signing_keys.list,
        )


class AsyncSigningKeysResourceWithRawResponse:
    def __init__(self, signing_keys: AsyncSigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = async_to_raw_response_wrapper(
            signing_keys.create,
        )
        self.list = async_to_raw_response_wrapper(
            signing_keys.list,
        )


class SigningKeysResourceWithStreamingResponse:
    def __init__(self, signing_keys: SigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = to_streamed_response_wrapper(
            signing_keys.create,
        )
        self.list = to_streamed_response_wrapper(
            signing_keys.list,
        )


class AsyncSigningKeysResourceWithStreamingResponse:
    def __init__(self, signing_keys: AsyncSigningKeysResource) -> None:
        self._signing_keys = signing_keys

        self.create = async_to_streamed_response_wrapper(
            signing_keys.create,
        )
        self.list = async_to_streamed_response_wrapper(
            signing_keys.list,
        )

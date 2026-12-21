# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import (
    translation_list_params,
    translation_delete_params,
    translation_upsert_params,
    translation_discard_params,
    translation_retrieve_params,
    translation_validate_params,
    translation_unarchive_params,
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
from ..types.translation import Translation
from ..types.translation_request_param import TranslationRequestParam
from ..types.translation_delete_response import TranslationDeleteResponse
from ..types.translation_upsert_response import TranslationUpsertResponse
from ..types.translation_discard_response import TranslationDiscardResponse
from ..types.translation_retrieve_response import TranslationRetrieveResponse
from ..types.translation_validate_response import TranslationValidateResponse
from ..types.translation_unarchive_response import TranslationUnarchiveResponse

__all__ = ["TranslationsResource", "AsyncTranslationsResource"]


class TranslationsResource(SyncAPIResource):
    """Translations are per-locale string files that can be used in your templates."""

    @cached_property
    def with_raw_response(self) -> TranslationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return TranslationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TranslationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return TranslationsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        locale_code: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationRetrieveResponse:
        """
        Retrieve a translation by its locale and namespace, in a given environment.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          namespace: A specific namespace to filter translations for.

          tenant: A specific tenant to scope the translation to.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return self._get(
            path_template("/v1/translations/{locale_code}", locale_code=locale_code),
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
                        "format": format,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_retrieve_params.TranslationRetrieveParams,
                ),
            ),
            cast_to=TranslationRetrieveResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        annotate: bool | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        limit: int | Omit = omit,
        locale_code: str | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[Translation]:
        """Returns a paginated list of translations available in a given environment.

        The
        translations are returned in alphabetical order by locale code.

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          limit: The number of entries to fetch per-page.

          locale_code: A specific locale code to filter translations for.

          namespace: A specific namespace to filter translations for.

          tenant: A specific tenant to filter translations for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/translations",
            page=SyncEntriesCursor[Translation],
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
                        "format": format,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "limit": limit,
                        "locale_code": locale_code,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_list_params.TranslationListParams,
                ),
            ),
            model=Translation,
        )

    def delete(
        self,
        locale_code: str,
        *,
        environment: str | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationDeleteResponse:
        """
        Archives a translation, identified by its locale code, namespace and tenant,
        across all environments, not only the one in the request. The token needs the
        `translations:manage` permission in every environment that holds a copy of the
        translation.

        Archiving renames the translation's locale code in every environment, so a new
        translation can use it. Templates that use the translation's keys fall back to
        the base language or default locale, when one exists. Restore it with the
        unarchive endpoint, using its original locale code.

        Returns a 404 when no live translation matches, including when it's already
        archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          namespace: The namespace of the translation. Omit it for a translation without one.

          tenant: The tenant of the translation. Omit it for a translation without one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return self._delete(
            path_template("/v1/translations/{locale_code}", locale_code=locale_code),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "environment": environment,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_delete_params.TranslationDeleteParams,
                ),
            ),
            cast_to=TranslationDeleteResponse,
        )

    def discard(
        self,
        locale_code: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationDiscardResponse:
        """
        Discards the uncommitted changes to a translation in a given environment,
        returning it to its last committed version. Other environments aren't changed.

        Returns the translation unchanged when it has no uncommitted changes. Returns a
        422 when the translation has never been committed, or can't be changed in the
        environment.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          namespace: The namespace of the translation. Omit it for a translation without one.

          tenant: The tenant of the translation. Omit it for a translation without one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return self._put(
            path_template("/v1/translations/{locale_code}/discard", locale_code=locale_code),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "branch": branch,
                        "environment": environment,
                        "format": format,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_discard_params.TranslationDiscardParams,
                ),
            ),
            cast_to=TranslationDiscardResponse,
        )

    def unarchive(
        self,
        locale_code: str,
        *,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationUnarchiveResponse:
        """
        Restores an archived translation by its original locale code, namespace and
        tenant, with every copy archived alongside it in other environments. The token
        needs the `translations:manage` permission in every environment that holds a
        copy of the archived translation.

        When the translation was archived more than once, the most recent archive in the
        environment is restored.

        Returns a 404 when the translation isn't archived in the environment, including
        when an earlier or concurrent request already restored it. Returns a 422 with
        the code `key_in_use` when a live translation in any environment uses the locale
        code, namespace and tenant.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          namespace: The namespace of the translation. Omit it for a translation without one.

          tenant: The tenant of the translation. Omit it for a translation without one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return self._put(
            path_template("/v1/translations/{locale_code}/unarchive", locale_code=locale_code),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "environment": environment,
                        "format": format,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_unarchive_params.TranslationUnarchiveParams,
                ),
            ),
            cast_to=TranslationUnarchiveResponse,
        )

    def upsert(
        self,
        locale_code: str,
        *,
        namespace: str,
        translation: TranslationRequestParam,
        allow_empty: bool | Omit = omit,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        commit: bool | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        force: bool | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationUpsertResponse:
        """
        Updates a translation of a given locale code + namespace, or creates a new one
        if it does not yet exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          namespace: An optional namespace that identifies the translation.

          translation: A translation object with a content attribute used to update or create a
              translation.

          allow_empty: When used with commit, creates a new version with identical content and commits
              it if there are no unpublished changes.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          commit: Whether to commit the resource at the same time as modifying it.

          commit_message: The message to commit the resource with, only used if `commit` is `true`.

          environment: The environment slug. When omitted, the account's default environment is used.

          force: When set to true, forces the upsert to override existing content regardless of
              environment restrictions. This bypasses the development-only environment check
              and origin environment checks.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          tenant: An optional tenant to scope the translation to.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return self._put(
            path_template("/v1/translations/{locale_code}", locale_code=locale_code),
            body=maybe_transform({"translation": translation}, translation_upsert_params.TranslationUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "namespace": namespace,
                        "allow_empty": allow_empty,
                        "annotate": annotate,
                        "branch": branch,
                        "commit": commit,
                        "commit_message": commit_message,
                        "environment": environment,
                        "force": force,
                        "format": format,
                        "tenant": tenant,
                    },
                    translation_upsert_params.TranslationUpsertParams,
                ),
            ),
            cast_to=TranslationUpsertResponse,
        )

    def validate(
        self,
        locale_code: str,
        *,
        translation: TranslationRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationValidateResponse:
        """
        Validates a translation payload without persisting it.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          translation: A translation object with a content attribute used to update or create a
              translation.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return self._put(
            path_template("/v1/translations/{locale_code}/validate", locale_code=locale_code),
            body=maybe_transform({"translation": translation}, translation_validate_params.TranslationValidateParams),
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
                    translation_validate_params.TranslationValidateParams,
                ),
            ),
            cast_to=TranslationValidateResponse,
        )


class AsyncTranslationsResource(AsyncAPIResource):
    """Translations are per-locale string files that can be used in your templates."""

    @cached_property
    def with_raw_response(self) -> AsyncTranslationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTranslationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTranslationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncTranslationsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        locale_code: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationRetrieveResponse:
        """
        Retrieve a translation by its locale and namespace, in a given environment.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          namespace: A specific namespace to filter translations for.

          tenant: A specific tenant to scope the translation to.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return await self._get(
            path_template("/v1/translations/{locale_code}", locale_code=locale_code),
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
                        "format": format,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_retrieve_params.TranslationRetrieveParams,
                ),
            ),
            cast_to=TranslationRetrieveResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        annotate: bool | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        limit: int | Omit = omit,
        locale_code: str | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Translation, AsyncEntriesCursor[Translation]]:
        """Returns a paginated list of translations available in a given environment.

        The
        translations are returned in alphabetical order by locale code.

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          limit: The number of entries to fetch per-page.

          locale_code: A specific locale code to filter translations for.

          namespace: A specific namespace to filter translations for.

          tenant: A specific tenant to filter translations for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/translations",
            page=AsyncEntriesCursor[Translation],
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
                        "format": format,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "limit": limit,
                        "locale_code": locale_code,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_list_params.TranslationListParams,
                ),
            ),
            model=Translation,
        )

    async def delete(
        self,
        locale_code: str,
        *,
        environment: str | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationDeleteResponse:
        """
        Archives a translation, identified by its locale code, namespace and tenant,
        across all environments, not only the one in the request. The token needs the
        `translations:manage` permission in every environment that holds a copy of the
        translation.

        Archiving renames the translation's locale code in every environment, so a new
        translation can use it. Templates that use the translation's keys fall back to
        the base language or default locale, when one exists. Restore it with the
        unarchive endpoint, using its original locale code.

        Returns a 404 when no live translation matches, including when it's already
        archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          namespace: The namespace of the translation. Omit it for a translation without one.

          tenant: The tenant of the translation. Omit it for a translation without one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return await self._delete(
            path_template("/v1/translations/{locale_code}", locale_code=locale_code),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "environment": environment,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_delete_params.TranslationDeleteParams,
                ),
            ),
            cast_to=TranslationDeleteResponse,
        )

    async def discard(
        self,
        locale_code: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationDiscardResponse:
        """
        Discards the uncommitted changes to a translation in a given environment,
        returning it to its last committed version. Other environments aren't changed.

        Returns the translation unchanged when it has no uncommitted changes. Returns a
        422 when the translation has never been committed, or can't be changed in the
        environment.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          namespace: The namespace of the translation. Omit it for a translation without one.

          tenant: The tenant of the translation. Omit it for a translation without one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return await self._put(
            path_template("/v1/translations/{locale_code}/discard", locale_code=locale_code),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "branch": branch,
                        "environment": environment,
                        "format": format,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_discard_params.TranslationDiscardParams,
                ),
            ),
            cast_to=TranslationDiscardResponse,
        )

    async def unarchive(
        self,
        locale_code: str,
        *,
        environment: str | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        namespace: str | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationUnarchiveResponse:
        """
        Restores an archived translation by its original locale code, namespace and
        tenant, with every copy archived alongside it in other environments. The token
        needs the `translations:manage` permission in every environment that holds a
        copy of the archived translation.

        When the translation was archived more than once, the most recent archive in the
        environment is restored.

        Returns a 404 when the translation isn't archived in the environment, including
        when an earlier or concurrent request already restored it. Returns a 422 with
        the code `key_in_use` when a live translation in any environment uses the locale
        code, namespace and tenant.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          namespace: The namespace of the translation. Omit it for a translation without one.

          tenant: The tenant of the translation. Omit it for a translation without one.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return await self._put(
            path_template("/v1/translations/{locale_code}/unarchive", locale_code=locale_code),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "environment": environment,
                        "format": format,
                        "namespace": namespace,
                        "tenant": tenant,
                    },
                    translation_unarchive_params.TranslationUnarchiveParams,
                ),
            ),
            cast_to=TranslationUnarchiveResponse,
        )

    async def upsert(
        self,
        locale_code: str,
        *,
        namespace: str,
        translation: TranslationRequestParam,
        allow_empty: bool | Omit = omit,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        commit: bool | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        force: bool | Omit = omit,
        format: Literal["json", "po"] | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationUpsertResponse:
        """
        Updates a translation of a given locale code + namespace, or creates a new one
        if it does not yet exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          namespace: An optional namespace that identifies the translation.

          translation: A translation object with a content attribute used to update or create a
              translation.

          allow_empty: When used with commit, creates a new version with identical content and commits
              it if there are no unpublished changes.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          commit: Whether to commit the resource at the same time as modifying it.

          commit_message: The message to commit the resource with, only used if `commit` is `true`.

          environment: The environment slug. When omitted, the account's default environment is used.

          force: When set to true, forces the upsert to override existing content regardless of
              environment restrictions. This bypasses the development-only environment check
              and origin environment checks.

          format: Optionally specify the returned content format. Supports 'json' and 'po'.
              Defaults to 'json'.

          tenant: An optional tenant to scope the translation to.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return await self._put(
            path_template("/v1/translations/{locale_code}", locale_code=locale_code),
            body=await async_maybe_transform(
                {"translation": translation}, translation_upsert_params.TranslationUpsertParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "namespace": namespace,
                        "allow_empty": allow_empty,
                        "annotate": annotate,
                        "branch": branch,
                        "commit": commit,
                        "commit_message": commit_message,
                        "environment": environment,
                        "force": force,
                        "format": format,
                        "tenant": tenant,
                    },
                    translation_upsert_params.TranslationUpsertParams,
                ),
            ),
            cast_to=TranslationUpsertResponse,
        )

    async def validate(
        self,
        locale_code: str,
        *,
        translation: TranslationRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TranslationValidateResponse:
        """
        Validates a translation payload without persisting it.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          translation: A translation object with a content attribute used to update or create a
              translation.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not locale_code:
            raise ValueError(f"Expected a non-empty value for `locale_code` but received {locale_code!r}")
        return await self._put(
            path_template("/v1/translations/{locale_code}/validate", locale_code=locale_code),
            body=await async_maybe_transform(
                {"translation": translation}, translation_validate_params.TranslationValidateParams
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
                    translation_validate_params.TranslationValidateParams,
                ),
            ),
            cast_to=TranslationValidateResponse,
        )


class TranslationsResourceWithRawResponse:
    def __init__(self, translations: TranslationsResource) -> None:
        self._translations = translations

        self.retrieve = to_raw_response_wrapper(
            translations.retrieve,
        )
        self.list = to_raw_response_wrapper(
            translations.list,
        )
        self.delete = to_raw_response_wrapper(
            translations.delete,
        )
        self.discard = to_raw_response_wrapper(
            translations.discard,
        )
        self.unarchive = to_raw_response_wrapper(
            translations.unarchive,
        )
        self.upsert = to_raw_response_wrapper(
            translations.upsert,
        )
        self.validate = to_raw_response_wrapper(
            translations.validate,
        )


class AsyncTranslationsResourceWithRawResponse:
    def __init__(self, translations: AsyncTranslationsResource) -> None:
        self._translations = translations

        self.retrieve = async_to_raw_response_wrapper(
            translations.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            translations.list,
        )
        self.delete = async_to_raw_response_wrapper(
            translations.delete,
        )
        self.discard = async_to_raw_response_wrapper(
            translations.discard,
        )
        self.unarchive = async_to_raw_response_wrapper(
            translations.unarchive,
        )
        self.upsert = async_to_raw_response_wrapper(
            translations.upsert,
        )
        self.validate = async_to_raw_response_wrapper(
            translations.validate,
        )


class TranslationsResourceWithStreamingResponse:
    def __init__(self, translations: TranslationsResource) -> None:
        self._translations = translations

        self.retrieve = to_streamed_response_wrapper(
            translations.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            translations.list,
        )
        self.delete = to_streamed_response_wrapper(
            translations.delete,
        )
        self.discard = to_streamed_response_wrapper(
            translations.discard,
        )
        self.unarchive = to_streamed_response_wrapper(
            translations.unarchive,
        )
        self.upsert = to_streamed_response_wrapper(
            translations.upsert,
        )
        self.validate = to_streamed_response_wrapper(
            translations.validate,
        )


class AsyncTranslationsResourceWithStreamingResponse:
    def __init__(self, translations: AsyncTranslationsResource) -> None:
        self._translations = translations

        self.retrieve = async_to_streamed_response_wrapper(
            translations.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            translations.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            translations.delete,
        )
        self.discard = async_to_streamed_response_wrapper(
            translations.discard,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            translations.unarchive,
        )
        self.upsert = async_to_streamed_response_wrapper(
            translations.upsert,
        )
        self.validate = async_to_streamed_response_wrapper(
            translations.validate,
        )

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import (
    is_given,
    is_mapping_t,
    get_async_library,
)
from ._compat import cached_property
from ._version import __version__
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError, KnockMgmtError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

if TYPE_CHECKING:
    from .resources import (
        auth,
        tags,
        goals,
        assets,
        guides,
        billing,
        commits,
        domains,
        members,
        schemas,
        api_keys,
        api_logs,
        branches,
        channels,
        feedback,
        partials,
        webhooks,
        analytics,
        audiences,
        templates,
        variables,
        workflows,
        audit_logs,
        broadcasts,
        warehouses,
        data_sources,
        environments,
        guide_groups,
        signing_keys,
        translations,
        email_layouts,
        message_types,
        channel_groups,
        warehouse_syncs,
        channel_providers,
        headless_accounts,
        preference_center,
        reusable_requests,
        preference_categories,
    )
    from .resources.auth import AuthResource, AsyncAuthResource
    from .resources.tags import TagsResource, AsyncTagsResource
    from .resources.assets import AssetsResource, AsyncAssetsResource
    from .resources.guides import GuidesResource, AsyncGuidesResource
    from .resources.billing import BillingResource, AsyncBillingResource
    from .resources.commits import CommitsResource, AsyncCommitsResource
    from .resources.domains import DomainsResource, AsyncDomainsResource
    from .resources.members import MembersResource, AsyncMembersResource
    from .resources.schemas import SchemasResource, AsyncSchemasResource
    from .resources.api_keys import APIKeysResource, AsyncAPIKeysResource
    from .resources.api_logs import APILogsResource, AsyncAPILogsResource
    from .resources.branches import BranchesResource, AsyncBranchesResource
    from .resources.channels import ChannelsResource, AsyncChannelsResource
    from .resources.feedback import FeedbackResource, AsyncFeedbackResource
    from .resources.partials import PartialsResource, AsyncPartialsResource
    from .resources.webhooks import WebhooksResource, AsyncWebhooksResource
    from .resources.analytics import AnalyticsResource, AsyncAnalyticsResource
    from .resources.audiences import AudiencesResource, AsyncAudiencesResource
    from .resources.templates import TemplatesResource, AsyncTemplatesResource
    from .resources.variables import VariablesResource, AsyncVariablesResource
    from .resources.audit_logs import AuditLogsResource, AsyncAuditLogsResource
    from .resources.broadcasts import BroadcastsResource, AsyncBroadcastsResource
    from .resources.warehouses import WarehousesResource, AsyncWarehousesResource
    from .resources.goals.goals import GoalsResource, AsyncGoalsResource
    from .resources.data_sources import DataSourcesResource, AsyncDataSourcesResource
    from .resources.guide_groups import GuideGroupsResource, AsyncGuideGroupsResource
    from .resources.signing_keys import SigningKeysResource, AsyncSigningKeysResource
    from .resources.translations import TranslationsResource, AsyncTranslationsResource
    from .resources.email_layouts import EmailLayoutsResource, AsyncEmailLayoutsResource
    from .resources.message_types import MessageTypesResource, AsyncMessageTypesResource
    from .resources.channel_groups import ChannelGroupsResource, AsyncChannelGroupsResource
    from .resources.warehouse_syncs import WarehouseSyncsResource, AsyncWarehouseSyncsResource
    from .resources.channel_providers import ChannelProvidersResource, AsyncChannelProvidersResource
    from .resources.headless_accounts import HeadlessAccountsResource, AsyncHeadlessAccountsResource
    from .resources.preference_center import PreferenceCenterResource, AsyncPreferenceCenterResource
    from .resources.reusable_requests import ReusableRequestsResource, AsyncReusableRequestsResource
    from .resources.workflows.workflows import WorkflowsResource, AsyncWorkflowsResource
    from .resources.preference_categories import PreferenceCategoriesResource, AsyncPreferenceCategoriesResource
    from .resources.environments.environments import EnvironmentsResource, AsyncEnvironmentsResource

__all__ = [
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
    "KnockMgmt",
    "AsyncKnockMgmt",
    "Client",
    "AsyncClient",
]


class KnockMgmt(SyncAPIClient):
    # client options
    service_token: str

    def __init__(
        self,
        *,
        service_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous KnockMgmt client instance.

        This automatically infers the `service_token` argument from the `KNOCK_SERVICE_TOKEN` environment variable if it is not provided.
        """
        if service_token is None:
            service_token = os.environ.get("KNOCK_SERVICE_TOKEN")
        if service_token is None:
            raise KnockMgmtError(
                "The service_token client option must be set either by passing service_token to the client or by setting the KNOCK_SERVICE_TOKEN environment variable"
            )
        self.service_token = service_token

        if base_url is None:
            base_url = os.environ.get("KNOCK_MGMT_BASE_URL")
        if base_url is None:
            base_url = f"https://control.knock.app"

        custom_headers_env = os.environ.get("KNOCK_MGMT_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def templates(self) -> TemplatesResource:
        from .resources.templates import TemplatesResource

        return TemplatesResource(self)

    @cached_property
    def email_layouts(self) -> EmailLayoutsResource:
        """Email layouts wrap your email templates and provide a consistent look and feel."""
        from .resources.email_layouts import EmailLayoutsResource

        return EmailLayoutsResource(self)

    @cached_property
    def commits(self) -> CommitsResource:
        """Commits are versioned changes to resources."""
        from .resources.commits import CommitsResource

        return CommitsResource(self)

    @cached_property
    def partials(self) -> PartialsResource:
        """Partials allow you to reuse content across templates."""
        from .resources.partials import PartialsResource

        return PartialsResource(self)

    @cached_property
    def translations(self) -> TranslationsResource:
        """Translations are per-locale string files that can be used in your templates."""
        from .resources.translations import TranslationsResource

        return TranslationsResource(self)

    @cached_property
    def workflows(self) -> WorkflowsResource:
        from .resources.workflows import WorkflowsResource

        return WorkflowsResource(self)

    @cached_property
    def message_types(self) -> MessageTypesResource:
        """
        A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
        """
        from .resources.message_types import MessageTypesResource

        return MessageTypesResource(self)

    @cached_property
    def auth(self) -> AuthResource:
        """Resources for managing your Knock account."""
        from .resources.auth import AuthResource

        return AuthResource(self)

    @cached_property
    def api_keys(self) -> APIKeysResource:
        """API keys authenticate requests to the Knock API in an environment."""
        from .resources.api_keys import APIKeysResource

        return APIKeysResource(self)

    @cached_property
    def channel_groups(self) -> ChannelGroupsResource:
        from .resources.channel_groups import ChannelGroupsResource

        return ChannelGroupsResource(self)

    @cached_property
    def channels(self) -> ChannelsResource:
        from .resources.channels import ChannelsResource

        return ChannelsResource(self)

    @cached_property
    def members(self) -> MembersResource:
        from .resources.members import MembersResource

        return MembersResource(self)

    @cached_property
    def data_sources(self) -> DataSourcesResource:
        """Sources receive external events that can trigger Knock actions."""
        from .resources.data_sources import DataSourcesResource

        return DataSourcesResource(self)

    @cached_property
    def environments(self) -> EnvironmentsResource:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        from .resources.environments import EnvironmentsResource

        return EnvironmentsResource(self)

    @cached_property
    def variables(self) -> VariablesResource:
        from .resources.variables import VariablesResource

        return VariablesResource(self)

    @cached_property
    def guides(self) -> GuidesResource:
        from .resources.guides import GuidesResource

        return GuidesResource(self)

    @cached_property
    def branches(self) -> BranchesResource:
        """Branches in Knock are a way to isolate changes to your Knock resources."""
        from .resources.branches import BranchesResource

        return BranchesResource(self)

    @cached_property
    def broadcasts(self) -> BroadcastsResource:
        from .resources.broadcasts import BroadcastsResource

        return BroadcastsResource(self)

    @cached_property
    def audiences(self) -> AudiencesResource:
        """Audiences define sets of users that can be targeted for notifications."""
        from .resources.audiences import AudiencesResource

        return AudiencesResource(self)

    @cached_property
    def goals(self) -> GoalsResource:
        """
        Goals define event conditions that are tracked and attributed to messaging resources.
        """
        from .resources.goals import GoalsResource

        return GoalsResource(self)

    @cached_property
    def assets(self) -> AssetsResource:
        """Assets are uploaded files available to your Knock account."""
        from .resources.assets import AssetsResource

        return AssetsResource(self)

    @cached_property
    def tags(self) -> TagsResource:
        """
        Tags are a project-level catalog of labels that can be applied to workflows, partials, guides, and broadcasts.
        """
        from .resources.tags import TagsResource

        return TagsResource(self)

    @cached_property
    def schemas(self) -> SchemasResource:
        from .resources.schemas import SchemasResource

        return SchemasResource(self)

    @cached_property
    def preference_center(self) -> PreferenceCenterResource:
        from .resources.preference_center import PreferenceCenterResource

        return PreferenceCenterResource(self)

    @cached_property
    def billing(self) -> BillingResource:
        """Resources for managing your Knock account."""
        from .resources.billing import BillingResource

        return BillingResource(self)

    @cached_property
    def preference_categories(self) -> PreferenceCategoriesResource:
        """
        Preference categories are a project-level catalog of categories that can be applied to workflows and broadcasts.
        """
        from .resources.preference_categories import PreferenceCategoriesResource

        return PreferenceCategoriesResource(self)

    @cached_property
    def reusable_requests(self) -> ReusableRequestsResource:
        """
        Reusable requests are HTTP steps that workflows can link to and share across an account.
        """
        from .resources.reusable_requests import ReusableRequestsResource

        return ReusableRequestsResource(self)

    @cached_property
    def audit_logs(self) -> AuditLogsResource:
        from .resources.audit_logs import AuditLogsResource

        return AuditLogsResource(self)

    @cached_property
    def webhooks(self) -> WebhooksResource:
        from .resources.webhooks import WebhooksResource

        return WebhooksResource(self)

    @cached_property
    def warehouse_syncs(self) -> WarehouseSyncsResource:
        """
        Warehouse syncs read rows from a warehouse on a schedule and write them to Knock.
        """
        from .resources.warehouse_syncs import WarehouseSyncsResource

        return WarehouseSyncsResource(self)

    @cached_property
    def headless_accounts(self) -> HeadlessAccountsResource:
        """
        Headless accounts let an agent create a Knock account on its own and hand it to a person to claim.
        """
        from .resources.headless_accounts import HeadlessAccountsResource

        return HeadlessAccountsResource(self)

    @cached_property
    def warehouses(self) -> WarehousesResource:
        """Warehouses are the databases in your data warehouse that Knock reads from."""
        from .resources.warehouses import WarehousesResource

        return WarehousesResource(self)

    @cached_property
    def feedback(self) -> FeedbackResource:
        """Feedback lets you report bugs, friction, and feature requests to Knock."""
        from .resources.feedback import FeedbackResource

        return FeedbackResource(self)

    @cached_property
    def channel_providers(self) -> ChannelProvidersResource:
        from .resources.channel_providers import ChannelProvidersResource

        return ChannelProvidersResource(self)

    @cached_property
    def guide_groups(self) -> GuideGroupsResource:
        """
        Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
        """
        from .resources.guide_groups import GuideGroupsResource

        return GuideGroupsResource(self)

    @cached_property
    def domains(self) -> DomainsResource:
        """
        Domains are custom hostnames an account uses in place of Knock's, such as for the hosted preference center.
        """
        from .resources.domains import DomainsResource

        return DomainsResource(self)

    @cached_property
    def signing_keys(self) -> SigningKeysResource:
        """
        Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
        """
        from .resources.signing_keys import SigningKeysResource

        return SigningKeysResource(self)

    @cached_property
    def analytics(self) -> AnalyticsResource:
        """
        Analytics report message counts and engagement for the resources in an environment.
        """
        from .resources.analytics import AnalyticsResource

        return AnalyticsResource(self)

    @cached_property
    def api_logs(self) -> APILogsResource:
        """
        API logs record the requests made to the Knock API in an environment and the responses they got.
        """
        from .resources.api_logs import APILogsResource

        return APILogsResource(self)

    @cached_property
    def with_raw_response(self) -> KnockMgmtWithRawResponse:
        return KnockMgmtWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> KnockMgmtWithStreamedResponse:
        return KnockMgmtWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="brackets")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        service_token = self.service_token
        return {"Authorization": f"Bearer {service_token}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": "false",
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        service_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            service_token=service_token or self.service_token,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncKnockMgmt(AsyncAPIClient):
    # client options
    service_token: str

    def __init__(
        self,
        *,
        service_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncKnockMgmt client instance.

        This automatically infers the `service_token` argument from the `KNOCK_SERVICE_TOKEN` environment variable if it is not provided.
        """
        if service_token is None:
            service_token = os.environ.get("KNOCK_SERVICE_TOKEN")
        if service_token is None:
            raise KnockMgmtError(
                "The service_token client option must be set either by passing service_token to the client or by setting the KNOCK_SERVICE_TOKEN environment variable"
            )
        self.service_token = service_token

        if base_url is None:
            base_url = os.environ.get("KNOCK_MGMT_BASE_URL")
        if base_url is None:
            base_url = f"https://control.knock.app"

        custom_headers_env = os.environ.get("KNOCK_MGMT_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def templates(self) -> AsyncTemplatesResource:
        from .resources.templates import AsyncTemplatesResource

        return AsyncTemplatesResource(self)

    @cached_property
    def email_layouts(self) -> AsyncEmailLayoutsResource:
        """Email layouts wrap your email templates and provide a consistent look and feel."""
        from .resources.email_layouts import AsyncEmailLayoutsResource

        return AsyncEmailLayoutsResource(self)

    @cached_property
    def commits(self) -> AsyncCommitsResource:
        """Commits are versioned changes to resources."""
        from .resources.commits import AsyncCommitsResource

        return AsyncCommitsResource(self)

    @cached_property
    def partials(self) -> AsyncPartialsResource:
        """Partials allow you to reuse content across templates."""
        from .resources.partials import AsyncPartialsResource

        return AsyncPartialsResource(self)

    @cached_property
    def translations(self) -> AsyncTranslationsResource:
        """Translations are per-locale string files that can be used in your templates."""
        from .resources.translations import AsyncTranslationsResource

        return AsyncTranslationsResource(self)

    @cached_property
    def workflows(self) -> AsyncWorkflowsResource:
        from .resources.workflows import AsyncWorkflowsResource

        return AsyncWorkflowsResource(self)

    @cached_property
    def message_types(self) -> AsyncMessageTypesResource:
        """
        A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
        """
        from .resources.message_types import AsyncMessageTypesResource

        return AsyncMessageTypesResource(self)

    @cached_property
    def auth(self) -> AsyncAuthResource:
        """Resources for managing your Knock account."""
        from .resources.auth import AsyncAuthResource

        return AsyncAuthResource(self)

    @cached_property
    def api_keys(self) -> AsyncAPIKeysResource:
        """API keys authenticate requests to the Knock API in an environment."""
        from .resources.api_keys import AsyncAPIKeysResource

        return AsyncAPIKeysResource(self)

    @cached_property
    def channel_groups(self) -> AsyncChannelGroupsResource:
        from .resources.channel_groups import AsyncChannelGroupsResource

        return AsyncChannelGroupsResource(self)

    @cached_property
    def channels(self) -> AsyncChannelsResource:
        from .resources.channels import AsyncChannelsResource

        return AsyncChannelsResource(self)

    @cached_property
    def members(self) -> AsyncMembersResource:
        from .resources.members import AsyncMembersResource

        return AsyncMembersResource(self)

    @cached_property
    def data_sources(self) -> AsyncDataSourcesResource:
        """Sources receive external events that can trigger Knock actions."""
        from .resources.data_sources import AsyncDataSourcesResource

        return AsyncDataSourcesResource(self)

    @cached_property
    def environments(self) -> AsyncEnvironmentsResource:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        from .resources.environments import AsyncEnvironmentsResource

        return AsyncEnvironmentsResource(self)

    @cached_property
    def variables(self) -> AsyncVariablesResource:
        from .resources.variables import AsyncVariablesResource

        return AsyncVariablesResource(self)

    @cached_property
    def guides(self) -> AsyncGuidesResource:
        from .resources.guides import AsyncGuidesResource

        return AsyncGuidesResource(self)

    @cached_property
    def branches(self) -> AsyncBranchesResource:
        """Branches in Knock are a way to isolate changes to your Knock resources."""
        from .resources.branches import AsyncBranchesResource

        return AsyncBranchesResource(self)

    @cached_property
    def broadcasts(self) -> AsyncBroadcastsResource:
        from .resources.broadcasts import AsyncBroadcastsResource

        return AsyncBroadcastsResource(self)

    @cached_property
    def audiences(self) -> AsyncAudiencesResource:
        """Audiences define sets of users that can be targeted for notifications."""
        from .resources.audiences import AsyncAudiencesResource

        return AsyncAudiencesResource(self)

    @cached_property
    def goals(self) -> AsyncGoalsResource:
        """
        Goals define event conditions that are tracked and attributed to messaging resources.
        """
        from .resources.goals import AsyncGoalsResource

        return AsyncGoalsResource(self)

    @cached_property
    def assets(self) -> AsyncAssetsResource:
        """Assets are uploaded files available to your Knock account."""
        from .resources.assets import AsyncAssetsResource

        return AsyncAssetsResource(self)

    @cached_property
    def tags(self) -> AsyncTagsResource:
        """
        Tags are a project-level catalog of labels that can be applied to workflows, partials, guides, and broadcasts.
        """
        from .resources.tags import AsyncTagsResource

        return AsyncTagsResource(self)

    @cached_property
    def schemas(self) -> AsyncSchemasResource:
        from .resources.schemas import AsyncSchemasResource

        return AsyncSchemasResource(self)

    @cached_property
    def preference_center(self) -> AsyncPreferenceCenterResource:
        from .resources.preference_center import AsyncPreferenceCenterResource

        return AsyncPreferenceCenterResource(self)

    @cached_property
    def billing(self) -> AsyncBillingResource:
        """Resources for managing your Knock account."""
        from .resources.billing import AsyncBillingResource

        return AsyncBillingResource(self)

    @cached_property
    def preference_categories(self) -> AsyncPreferenceCategoriesResource:
        """
        Preference categories are a project-level catalog of categories that can be applied to workflows and broadcasts.
        """
        from .resources.preference_categories import AsyncPreferenceCategoriesResource

        return AsyncPreferenceCategoriesResource(self)

    @cached_property
    def reusable_requests(self) -> AsyncReusableRequestsResource:
        """
        Reusable requests are HTTP steps that workflows can link to and share across an account.
        """
        from .resources.reusable_requests import AsyncReusableRequestsResource

        return AsyncReusableRequestsResource(self)

    @cached_property
    def audit_logs(self) -> AsyncAuditLogsResource:
        from .resources.audit_logs import AsyncAuditLogsResource

        return AsyncAuditLogsResource(self)

    @cached_property
    def webhooks(self) -> AsyncWebhooksResource:
        from .resources.webhooks import AsyncWebhooksResource

        return AsyncWebhooksResource(self)

    @cached_property
    def warehouse_syncs(self) -> AsyncWarehouseSyncsResource:
        """
        Warehouse syncs read rows from a warehouse on a schedule and write them to Knock.
        """
        from .resources.warehouse_syncs import AsyncWarehouseSyncsResource

        return AsyncWarehouseSyncsResource(self)

    @cached_property
    def headless_accounts(self) -> AsyncHeadlessAccountsResource:
        """
        Headless accounts let an agent create a Knock account on its own and hand it to a person to claim.
        """
        from .resources.headless_accounts import AsyncHeadlessAccountsResource

        return AsyncHeadlessAccountsResource(self)

    @cached_property
    def warehouses(self) -> AsyncWarehousesResource:
        """Warehouses are the databases in your data warehouse that Knock reads from."""
        from .resources.warehouses import AsyncWarehousesResource

        return AsyncWarehousesResource(self)

    @cached_property
    def feedback(self) -> AsyncFeedbackResource:
        """Feedback lets you report bugs, friction, and feature requests to Knock."""
        from .resources.feedback import AsyncFeedbackResource

        return AsyncFeedbackResource(self)

    @cached_property
    def channel_providers(self) -> AsyncChannelProvidersResource:
        from .resources.channel_providers import AsyncChannelProvidersResource

        return AsyncChannelProvidersResource(self)

    @cached_property
    def guide_groups(self) -> AsyncGuideGroupsResource:
        """
        Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
        """
        from .resources.guide_groups import AsyncGuideGroupsResource

        return AsyncGuideGroupsResource(self)

    @cached_property
    def domains(self) -> AsyncDomainsResource:
        """
        Domains are custom hostnames an account uses in place of Knock's, such as for the hosted preference center.
        """
        from .resources.domains import AsyncDomainsResource

        return AsyncDomainsResource(self)

    @cached_property
    def signing_keys(self) -> AsyncSigningKeysResource:
        """
        Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
        """
        from .resources.signing_keys import AsyncSigningKeysResource

        return AsyncSigningKeysResource(self)

    @cached_property
    def analytics(self) -> AsyncAnalyticsResource:
        """
        Analytics report message counts and engagement for the resources in an environment.
        """
        from .resources.analytics import AsyncAnalyticsResource

        return AsyncAnalyticsResource(self)

    @cached_property
    def api_logs(self) -> AsyncAPILogsResource:
        """
        API logs record the requests made to the Knock API in an environment and the responses they got.
        """
        from .resources.api_logs import AsyncAPILogsResource

        return AsyncAPILogsResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncKnockMgmtWithRawResponse:
        return AsyncKnockMgmtWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncKnockMgmtWithStreamedResponse:
        return AsyncKnockMgmtWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="brackets")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        service_token = self.service_token
        return {"Authorization": f"Bearer {service_token}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": f"async:{get_async_library()}",
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        service_token: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            service_token=service_token or self.service_token,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class KnockMgmtWithRawResponse:
    _client: KnockMgmt

    def __init__(self, client: KnockMgmt) -> None:
        self._client = client

    @cached_property
    def templates(self) -> templates.TemplatesResourceWithRawResponse:
        from .resources.templates import TemplatesResourceWithRawResponse

        return TemplatesResourceWithRawResponse(self._client.templates)

    @cached_property
    def email_layouts(self) -> email_layouts.EmailLayoutsResourceWithRawResponse:
        """Email layouts wrap your email templates and provide a consistent look and feel."""
        from .resources.email_layouts import EmailLayoutsResourceWithRawResponse

        return EmailLayoutsResourceWithRawResponse(self._client.email_layouts)

    @cached_property
    def commits(self) -> commits.CommitsResourceWithRawResponse:
        """Commits are versioned changes to resources."""
        from .resources.commits import CommitsResourceWithRawResponse

        return CommitsResourceWithRawResponse(self._client.commits)

    @cached_property
    def partials(self) -> partials.PartialsResourceWithRawResponse:
        """Partials allow you to reuse content across templates."""
        from .resources.partials import PartialsResourceWithRawResponse

        return PartialsResourceWithRawResponse(self._client.partials)

    @cached_property
    def translations(self) -> translations.TranslationsResourceWithRawResponse:
        """Translations are per-locale string files that can be used in your templates."""
        from .resources.translations import TranslationsResourceWithRawResponse

        return TranslationsResourceWithRawResponse(self._client.translations)

    @cached_property
    def workflows(self) -> workflows.WorkflowsResourceWithRawResponse:
        from .resources.workflows import WorkflowsResourceWithRawResponse

        return WorkflowsResourceWithRawResponse(self._client.workflows)

    @cached_property
    def message_types(self) -> message_types.MessageTypesResourceWithRawResponse:
        """
        A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
        """
        from .resources.message_types import MessageTypesResourceWithRawResponse

        return MessageTypesResourceWithRawResponse(self._client.message_types)

    @cached_property
    def auth(self) -> auth.AuthResourceWithRawResponse:
        """Resources for managing your Knock account."""
        from .resources.auth import AuthResourceWithRawResponse

        return AuthResourceWithRawResponse(self._client.auth)

    @cached_property
    def api_keys(self) -> api_keys.APIKeysResourceWithRawResponse:
        """API keys authenticate requests to the Knock API in an environment."""
        from .resources.api_keys import APIKeysResourceWithRawResponse

        return APIKeysResourceWithRawResponse(self._client.api_keys)

    @cached_property
    def channel_groups(self) -> channel_groups.ChannelGroupsResourceWithRawResponse:
        from .resources.channel_groups import ChannelGroupsResourceWithRawResponse

        return ChannelGroupsResourceWithRawResponse(self._client.channel_groups)

    @cached_property
    def channels(self) -> channels.ChannelsResourceWithRawResponse:
        from .resources.channels import ChannelsResourceWithRawResponse

        return ChannelsResourceWithRawResponse(self._client.channels)

    @cached_property
    def members(self) -> members.MembersResourceWithRawResponse:
        from .resources.members import MembersResourceWithRawResponse

        return MembersResourceWithRawResponse(self._client.members)

    @cached_property
    def data_sources(self) -> data_sources.DataSourcesResourceWithRawResponse:
        """Sources receive external events that can trigger Knock actions."""
        from .resources.data_sources import DataSourcesResourceWithRawResponse

        return DataSourcesResourceWithRawResponse(self._client.data_sources)

    @cached_property
    def environments(self) -> environments.EnvironmentsResourceWithRawResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        from .resources.environments import EnvironmentsResourceWithRawResponse

        return EnvironmentsResourceWithRawResponse(self._client.environments)

    @cached_property
    def variables(self) -> variables.VariablesResourceWithRawResponse:
        from .resources.variables import VariablesResourceWithRawResponse

        return VariablesResourceWithRawResponse(self._client.variables)

    @cached_property
    def guides(self) -> guides.GuidesResourceWithRawResponse:
        from .resources.guides import GuidesResourceWithRawResponse

        return GuidesResourceWithRawResponse(self._client.guides)

    @cached_property
    def branches(self) -> branches.BranchesResourceWithRawResponse:
        """Branches in Knock are a way to isolate changes to your Knock resources."""
        from .resources.branches import BranchesResourceWithRawResponse

        return BranchesResourceWithRawResponse(self._client.branches)

    @cached_property
    def broadcasts(self) -> broadcasts.BroadcastsResourceWithRawResponse:
        from .resources.broadcasts import BroadcastsResourceWithRawResponse

        return BroadcastsResourceWithRawResponse(self._client.broadcasts)

    @cached_property
    def audiences(self) -> audiences.AudiencesResourceWithRawResponse:
        """Audiences define sets of users that can be targeted for notifications."""
        from .resources.audiences import AudiencesResourceWithRawResponse

        return AudiencesResourceWithRawResponse(self._client.audiences)

    @cached_property
    def goals(self) -> goals.GoalsResourceWithRawResponse:
        """
        Goals define event conditions that are tracked and attributed to messaging resources.
        """
        from .resources.goals import GoalsResourceWithRawResponse

        return GoalsResourceWithRawResponse(self._client.goals)

    @cached_property
    def assets(self) -> assets.AssetsResourceWithRawResponse:
        """Assets are uploaded files available to your Knock account."""
        from .resources.assets import AssetsResourceWithRawResponse

        return AssetsResourceWithRawResponse(self._client.assets)

    @cached_property
    def tags(self) -> tags.TagsResourceWithRawResponse:
        """
        Tags are a project-level catalog of labels that can be applied to workflows, partials, guides, and broadcasts.
        """
        from .resources.tags import TagsResourceWithRawResponse

        return TagsResourceWithRawResponse(self._client.tags)

    @cached_property
    def schemas(self) -> schemas.SchemasResourceWithRawResponse:
        from .resources.schemas import SchemasResourceWithRawResponse

        return SchemasResourceWithRawResponse(self._client.schemas)

    @cached_property
    def preference_center(self) -> preference_center.PreferenceCenterResourceWithRawResponse:
        from .resources.preference_center import PreferenceCenterResourceWithRawResponse

        return PreferenceCenterResourceWithRawResponse(self._client.preference_center)

    @cached_property
    def billing(self) -> billing.BillingResourceWithRawResponse:
        """Resources for managing your Knock account."""
        from .resources.billing import BillingResourceWithRawResponse

        return BillingResourceWithRawResponse(self._client.billing)

    @cached_property
    def preference_categories(self) -> preference_categories.PreferenceCategoriesResourceWithRawResponse:
        """
        Preference categories are a project-level catalog of categories that can be applied to workflows and broadcasts.
        """
        from .resources.preference_categories import PreferenceCategoriesResourceWithRawResponse

        return PreferenceCategoriesResourceWithRawResponse(self._client.preference_categories)

    @cached_property
    def reusable_requests(self) -> reusable_requests.ReusableRequestsResourceWithRawResponse:
        """
        Reusable requests are HTTP steps that workflows can link to and share across an account.
        """
        from .resources.reusable_requests import ReusableRequestsResourceWithRawResponse

        return ReusableRequestsResourceWithRawResponse(self._client.reusable_requests)

    @cached_property
    def audit_logs(self) -> audit_logs.AuditLogsResourceWithRawResponse:
        from .resources.audit_logs import AuditLogsResourceWithRawResponse

        return AuditLogsResourceWithRawResponse(self._client.audit_logs)

    @cached_property
    def webhooks(self) -> webhooks.WebhooksResourceWithRawResponse:
        from .resources.webhooks import WebhooksResourceWithRawResponse

        return WebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def warehouse_syncs(self) -> warehouse_syncs.WarehouseSyncsResourceWithRawResponse:
        """
        Warehouse syncs read rows from a warehouse on a schedule and write them to Knock.
        """
        from .resources.warehouse_syncs import WarehouseSyncsResourceWithRawResponse

        return WarehouseSyncsResourceWithRawResponse(self._client.warehouse_syncs)

    @cached_property
    def headless_accounts(self) -> headless_accounts.HeadlessAccountsResourceWithRawResponse:
        """
        Headless accounts let an agent create a Knock account on its own and hand it to a person to claim.
        """
        from .resources.headless_accounts import HeadlessAccountsResourceWithRawResponse

        return HeadlessAccountsResourceWithRawResponse(self._client.headless_accounts)

    @cached_property
    def warehouses(self) -> warehouses.WarehousesResourceWithRawResponse:
        """Warehouses are the databases in your data warehouse that Knock reads from."""
        from .resources.warehouses import WarehousesResourceWithRawResponse

        return WarehousesResourceWithRawResponse(self._client.warehouses)

    @cached_property
    def feedback(self) -> feedback.FeedbackResourceWithRawResponse:
        """Feedback lets you report bugs, friction, and feature requests to Knock."""
        from .resources.feedback import FeedbackResourceWithRawResponse

        return FeedbackResourceWithRawResponse(self._client.feedback)

    @cached_property
    def channel_providers(self) -> channel_providers.ChannelProvidersResourceWithRawResponse:
        from .resources.channel_providers import ChannelProvidersResourceWithRawResponse

        return ChannelProvidersResourceWithRawResponse(self._client.channel_providers)

    @cached_property
    def guide_groups(self) -> guide_groups.GuideGroupsResourceWithRawResponse:
        """
        Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
        """
        from .resources.guide_groups import GuideGroupsResourceWithRawResponse

        return GuideGroupsResourceWithRawResponse(self._client.guide_groups)

    @cached_property
    def domains(self) -> domains.DomainsResourceWithRawResponse:
        """
        Domains are custom hostnames an account uses in place of Knock's, such as for the hosted preference center.
        """
        from .resources.domains import DomainsResourceWithRawResponse

        return DomainsResourceWithRawResponse(self._client.domains)

    @cached_property
    def signing_keys(self) -> signing_keys.SigningKeysResourceWithRawResponse:
        """
        Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
        """
        from .resources.signing_keys import SigningKeysResourceWithRawResponse

        return SigningKeysResourceWithRawResponse(self._client.signing_keys)

    @cached_property
    def analytics(self) -> analytics.AnalyticsResourceWithRawResponse:
        """
        Analytics report message counts and engagement for the resources in an environment.
        """
        from .resources.analytics import AnalyticsResourceWithRawResponse

        return AnalyticsResourceWithRawResponse(self._client.analytics)

    @cached_property
    def api_logs(self) -> api_logs.APILogsResourceWithRawResponse:
        """
        API logs record the requests made to the Knock API in an environment and the responses they got.
        """
        from .resources.api_logs import APILogsResourceWithRawResponse

        return APILogsResourceWithRawResponse(self._client.api_logs)


class AsyncKnockMgmtWithRawResponse:
    _client: AsyncKnockMgmt

    def __init__(self, client: AsyncKnockMgmt) -> None:
        self._client = client

    @cached_property
    def templates(self) -> templates.AsyncTemplatesResourceWithRawResponse:
        from .resources.templates import AsyncTemplatesResourceWithRawResponse

        return AsyncTemplatesResourceWithRawResponse(self._client.templates)

    @cached_property
    def email_layouts(self) -> email_layouts.AsyncEmailLayoutsResourceWithRawResponse:
        """Email layouts wrap your email templates and provide a consistent look and feel."""
        from .resources.email_layouts import AsyncEmailLayoutsResourceWithRawResponse

        return AsyncEmailLayoutsResourceWithRawResponse(self._client.email_layouts)

    @cached_property
    def commits(self) -> commits.AsyncCommitsResourceWithRawResponse:
        """Commits are versioned changes to resources."""
        from .resources.commits import AsyncCommitsResourceWithRawResponse

        return AsyncCommitsResourceWithRawResponse(self._client.commits)

    @cached_property
    def partials(self) -> partials.AsyncPartialsResourceWithRawResponse:
        """Partials allow you to reuse content across templates."""
        from .resources.partials import AsyncPartialsResourceWithRawResponse

        return AsyncPartialsResourceWithRawResponse(self._client.partials)

    @cached_property
    def translations(self) -> translations.AsyncTranslationsResourceWithRawResponse:
        """Translations are per-locale string files that can be used in your templates."""
        from .resources.translations import AsyncTranslationsResourceWithRawResponse

        return AsyncTranslationsResourceWithRawResponse(self._client.translations)

    @cached_property
    def workflows(self) -> workflows.AsyncWorkflowsResourceWithRawResponse:
        from .resources.workflows import AsyncWorkflowsResourceWithRawResponse

        return AsyncWorkflowsResourceWithRawResponse(self._client.workflows)

    @cached_property
    def message_types(self) -> message_types.AsyncMessageTypesResourceWithRawResponse:
        """
        A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
        """
        from .resources.message_types import AsyncMessageTypesResourceWithRawResponse

        return AsyncMessageTypesResourceWithRawResponse(self._client.message_types)

    @cached_property
    def auth(self) -> auth.AsyncAuthResourceWithRawResponse:
        """Resources for managing your Knock account."""
        from .resources.auth import AsyncAuthResourceWithRawResponse

        return AsyncAuthResourceWithRawResponse(self._client.auth)

    @cached_property
    def api_keys(self) -> api_keys.AsyncAPIKeysResourceWithRawResponse:
        """API keys authenticate requests to the Knock API in an environment."""
        from .resources.api_keys import AsyncAPIKeysResourceWithRawResponse

        return AsyncAPIKeysResourceWithRawResponse(self._client.api_keys)

    @cached_property
    def channel_groups(self) -> channel_groups.AsyncChannelGroupsResourceWithRawResponse:
        from .resources.channel_groups import AsyncChannelGroupsResourceWithRawResponse

        return AsyncChannelGroupsResourceWithRawResponse(self._client.channel_groups)

    @cached_property
    def channels(self) -> channels.AsyncChannelsResourceWithRawResponse:
        from .resources.channels import AsyncChannelsResourceWithRawResponse

        return AsyncChannelsResourceWithRawResponse(self._client.channels)

    @cached_property
    def members(self) -> members.AsyncMembersResourceWithRawResponse:
        from .resources.members import AsyncMembersResourceWithRawResponse

        return AsyncMembersResourceWithRawResponse(self._client.members)

    @cached_property
    def data_sources(self) -> data_sources.AsyncDataSourcesResourceWithRawResponse:
        """Sources receive external events that can trigger Knock actions."""
        from .resources.data_sources import AsyncDataSourcesResourceWithRawResponse

        return AsyncDataSourcesResourceWithRawResponse(self._client.data_sources)

    @cached_property
    def environments(self) -> environments.AsyncEnvironmentsResourceWithRawResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        from .resources.environments import AsyncEnvironmentsResourceWithRawResponse

        return AsyncEnvironmentsResourceWithRawResponse(self._client.environments)

    @cached_property
    def variables(self) -> variables.AsyncVariablesResourceWithRawResponse:
        from .resources.variables import AsyncVariablesResourceWithRawResponse

        return AsyncVariablesResourceWithRawResponse(self._client.variables)

    @cached_property
    def guides(self) -> guides.AsyncGuidesResourceWithRawResponse:
        from .resources.guides import AsyncGuidesResourceWithRawResponse

        return AsyncGuidesResourceWithRawResponse(self._client.guides)

    @cached_property
    def branches(self) -> branches.AsyncBranchesResourceWithRawResponse:
        """Branches in Knock are a way to isolate changes to your Knock resources."""
        from .resources.branches import AsyncBranchesResourceWithRawResponse

        return AsyncBranchesResourceWithRawResponse(self._client.branches)

    @cached_property
    def broadcasts(self) -> broadcasts.AsyncBroadcastsResourceWithRawResponse:
        from .resources.broadcasts import AsyncBroadcastsResourceWithRawResponse

        return AsyncBroadcastsResourceWithRawResponse(self._client.broadcasts)

    @cached_property
    def audiences(self) -> audiences.AsyncAudiencesResourceWithRawResponse:
        """Audiences define sets of users that can be targeted for notifications."""
        from .resources.audiences import AsyncAudiencesResourceWithRawResponse

        return AsyncAudiencesResourceWithRawResponse(self._client.audiences)

    @cached_property
    def goals(self) -> goals.AsyncGoalsResourceWithRawResponse:
        """
        Goals define event conditions that are tracked and attributed to messaging resources.
        """
        from .resources.goals import AsyncGoalsResourceWithRawResponse

        return AsyncGoalsResourceWithRawResponse(self._client.goals)

    @cached_property
    def assets(self) -> assets.AsyncAssetsResourceWithRawResponse:
        """Assets are uploaded files available to your Knock account."""
        from .resources.assets import AsyncAssetsResourceWithRawResponse

        return AsyncAssetsResourceWithRawResponse(self._client.assets)

    @cached_property
    def tags(self) -> tags.AsyncTagsResourceWithRawResponse:
        """
        Tags are a project-level catalog of labels that can be applied to workflows, partials, guides, and broadcasts.
        """
        from .resources.tags import AsyncTagsResourceWithRawResponse

        return AsyncTagsResourceWithRawResponse(self._client.tags)

    @cached_property
    def schemas(self) -> schemas.AsyncSchemasResourceWithRawResponse:
        from .resources.schemas import AsyncSchemasResourceWithRawResponse

        return AsyncSchemasResourceWithRawResponse(self._client.schemas)

    @cached_property
    def preference_center(self) -> preference_center.AsyncPreferenceCenterResourceWithRawResponse:
        from .resources.preference_center import AsyncPreferenceCenterResourceWithRawResponse

        return AsyncPreferenceCenterResourceWithRawResponse(self._client.preference_center)

    @cached_property
    def billing(self) -> billing.AsyncBillingResourceWithRawResponse:
        """Resources for managing your Knock account."""
        from .resources.billing import AsyncBillingResourceWithRawResponse

        return AsyncBillingResourceWithRawResponse(self._client.billing)

    @cached_property
    def preference_categories(self) -> preference_categories.AsyncPreferenceCategoriesResourceWithRawResponse:
        """
        Preference categories are a project-level catalog of categories that can be applied to workflows and broadcasts.
        """
        from .resources.preference_categories import AsyncPreferenceCategoriesResourceWithRawResponse

        return AsyncPreferenceCategoriesResourceWithRawResponse(self._client.preference_categories)

    @cached_property
    def reusable_requests(self) -> reusable_requests.AsyncReusableRequestsResourceWithRawResponse:
        """
        Reusable requests are HTTP steps that workflows can link to and share across an account.
        """
        from .resources.reusable_requests import AsyncReusableRequestsResourceWithRawResponse

        return AsyncReusableRequestsResourceWithRawResponse(self._client.reusable_requests)

    @cached_property
    def audit_logs(self) -> audit_logs.AsyncAuditLogsResourceWithRawResponse:
        from .resources.audit_logs import AsyncAuditLogsResourceWithRawResponse

        return AsyncAuditLogsResourceWithRawResponse(self._client.audit_logs)

    @cached_property
    def webhooks(self) -> webhooks.AsyncWebhooksResourceWithRawResponse:
        from .resources.webhooks import AsyncWebhooksResourceWithRawResponse

        return AsyncWebhooksResourceWithRawResponse(self._client.webhooks)

    @cached_property
    def warehouse_syncs(self) -> warehouse_syncs.AsyncWarehouseSyncsResourceWithRawResponse:
        """
        Warehouse syncs read rows from a warehouse on a schedule and write them to Knock.
        """
        from .resources.warehouse_syncs import AsyncWarehouseSyncsResourceWithRawResponse

        return AsyncWarehouseSyncsResourceWithRawResponse(self._client.warehouse_syncs)

    @cached_property
    def headless_accounts(self) -> headless_accounts.AsyncHeadlessAccountsResourceWithRawResponse:
        """
        Headless accounts let an agent create a Knock account on its own and hand it to a person to claim.
        """
        from .resources.headless_accounts import AsyncHeadlessAccountsResourceWithRawResponse

        return AsyncHeadlessAccountsResourceWithRawResponse(self._client.headless_accounts)

    @cached_property
    def warehouses(self) -> warehouses.AsyncWarehousesResourceWithRawResponse:
        """Warehouses are the databases in your data warehouse that Knock reads from."""
        from .resources.warehouses import AsyncWarehousesResourceWithRawResponse

        return AsyncWarehousesResourceWithRawResponse(self._client.warehouses)

    @cached_property
    def feedback(self) -> feedback.AsyncFeedbackResourceWithRawResponse:
        """Feedback lets you report bugs, friction, and feature requests to Knock."""
        from .resources.feedback import AsyncFeedbackResourceWithRawResponse

        return AsyncFeedbackResourceWithRawResponse(self._client.feedback)

    @cached_property
    def channel_providers(self) -> channel_providers.AsyncChannelProvidersResourceWithRawResponse:
        from .resources.channel_providers import AsyncChannelProvidersResourceWithRawResponse

        return AsyncChannelProvidersResourceWithRawResponse(self._client.channel_providers)

    @cached_property
    def guide_groups(self) -> guide_groups.AsyncGuideGroupsResourceWithRawResponse:
        """
        Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
        """
        from .resources.guide_groups import AsyncGuideGroupsResourceWithRawResponse

        return AsyncGuideGroupsResourceWithRawResponse(self._client.guide_groups)

    @cached_property
    def domains(self) -> domains.AsyncDomainsResourceWithRawResponse:
        """
        Domains are custom hostnames an account uses in place of Knock's, such as for the hosted preference center.
        """
        from .resources.domains import AsyncDomainsResourceWithRawResponse

        return AsyncDomainsResourceWithRawResponse(self._client.domains)

    @cached_property
    def signing_keys(self) -> signing_keys.AsyncSigningKeysResourceWithRawResponse:
        """
        Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
        """
        from .resources.signing_keys import AsyncSigningKeysResourceWithRawResponse

        return AsyncSigningKeysResourceWithRawResponse(self._client.signing_keys)

    @cached_property
    def analytics(self) -> analytics.AsyncAnalyticsResourceWithRawResponse:
        """
        Analytics report message counts and engagement for the resources in an environment.
        """
        from .resources.analytics import AsyncAnalyticsResourceWithRawResponse

        return AsyncAnalyticsResourceWithRawResponse(self._client.analytics)

    @cached_property
    def api_logs(self) -> api_logs.AsyncAPILogsResourceWithRawResponse:
        """
        API logs record the requests made to the Knock API in an environment and the responses they got.
        """
        from .resources.api_logs import AsyncAPILogsResourceWithRawResponse

        return AsyncAPILogsResourceWithRawResponse(self._client.api_logs)


class KnockMgmtWithStreamedResponse:
    _client: KnockMgmt

    def __init__(self, client: KnockMgmt) -> None:
        self._client = client

    @cached_property
    def templates(self) -> templates.TemplatesResourceWithStreamingResponse:
        from .resources.templates import TemplatesResourceWithStreamingResponse

        return TemplatesResourceWithStreamingResponse(self._client.templates)

    @cached_property
    def email_layouts(self) -> email_layouts.EmailLayoutsResourceWithStreamingResponse:
        """Email layouts wrap your email templates and provide a consistent look and feel."""
        from .resources.email_layouts import EmailLayoutsResourceWithStreamingResponse

        return EmailLayoutsResourceWithStreamingResponse(self._client.email_layouts)

    @cached_property
    def commits(self) -> commits.CommitsResourceWithStreamingResponse:
        """Commits are versioned changes to resources."""
        from .resources.commits import CommitsResourceWithStreamingResponse

        return CommitsResourceWithStreamingResponse(self._client.commits)

    @cached_property
    def partials(self) -> partials.PartialsResourceWithStreamingResponse:
        """Partials allow you to reuse content across templates."""
        from .resources.partials import PartialsResourceWithStreamingResponse

        return PartialsResourceWithStreamingResponse(self._client.partials)

    @cached_property
    def translations(self) -> translations.TranslationsResourceWithStreamingResponse:
        """Translations are per-locale string files that can be used in your templates."""
        from .resources.translations import TranslationsResourceWithStreamingResponse

        return TranslationsResourceWithStreamingResponse(self._client.translations)

    @cached_property
    def workflows(self) -> workflows.WorkflowsResourceWithStreamingResponse:
        from .resources.workflows import WorkflowsResourceWithStreamingResponse

        return WorkflowsResourceWithStreamingResponse(self._client.workflows)

    @cached_property
    def message_types(self) -> message_types.MessageTypesResourceWithStreamingResponse:
        """
        A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
        """
        from .resources.message_types import MessageTypesResourceWithStreamingResponse

        return MessageTypesResourceWithStreamingResponse(self._client.message_types)

    @cached_property
    def auth(self) -> auth.AuthResourceWithStreamingResponse:
        """Resources for managing your Knock account."""
        from .resources.auth import AuthResourceWithStreamingResponse

        return AuthResourceWithStreamingResponse(self._client.auth)

    @cached_property
    def api_keys(self) -> api_keys.APIKeysResourceWithStreamingResponse:
        """API keys authenticate requests to the Knock API in an environment."""
        from .resources.api_keys import APIKeysResourceWithStreamingResponse

        return APIKeysResourceWithStreamingResponse(self._client.api_keys)

    @cached_property
    def channel_groups(self) -> channel_groups.ChannelGroupsResourceWithStreamingResponse:
        from .resources.channel_groups import ChannelGroupsResourceWithStreamingResponse

        return ChannelGroupsResourceWithStreamingResponse(self._client.channel_groups)

    @cached_property
    def channels(self) -> channels.ChannelsResourceWithStreamingResponse:
        from .resources.channels import ChannelsResourceWithStreamingResponse

        return ChannelsResourceWithStreamingResponse(self._client.channels)

    @cached_property
    def members(self) -> members.MembersResourceWithStreamingResponse:
        from .resources.members import MembersResourceWithStreamingResponse

        return MembersResourceWithStreamingResponse(self._client.members)

    @cached_property
    def data_sources(self) -> data_sources.DataSourcesResourceWithStreamingResponse:
        """Sources receive external events that can trigger Knock actions."""
        from .resources.data_sources import DataSourcesResourceWithStreamingResponse

        return DataSourcesResourceWithStreamingResponse(self._client.data_sources)

    @cached_property
    def environments(self) -> environments.EnvironmentsResourceWithStreamingResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        from .resources.environments import EnvironmentsResourceWithStreamingResponse

        return EnvironmentsResourceWithStreamingResponse(self._client.environments)

    @cached_property
    def variables(self) -> variables.VariablesResourceWithStreamingResponse:
        from .resources.variables import VariablesResourceWithStreamingResponse

        return VariablesResourceWithStreamingResponse(self._client.variables)

    @cached_property
    def guides(self) -> guides.GuidesResourceWithStreamingResponse:
        from .resources.guides import GuidesResourceWithStreamingResponse

        return GuidesResourceWithStreamingResponse(self._client.guides)

    @cached_property
    def branches(self) -> branches.BranchesResourceWithStreamingResponse:
        """Branches in Knock are a way to isolate changes to your Knock resources."""
        from .resources.branches import BranchesResourceWithStreamingResponse

        return BranchesResourceWithStreamingResponse(self._client.branches)

    @cached_property
    def broadcasts(self) -> broadcasts.BroadcastsResourceWithStreamingResponse:
        from .resources.broadcasts import BroadcastsResourceWithStreamingResponse

        return BroadcastsResourceWithStreamingResponse(self._client.broadcasts)

    @cached_property
    def audiences(self) -> audiences.AudiencesResourceWithStreamingResponse:
        """Audiences define sets of users that can be targeted for notifications."""
        from .resources.audiences import AudiencesResourceWithStreamingResponse

        return AudiencesResourceWithStreamingResponse(self._client.audiences)

    @cached_property
    def goals(self) -> goals.GoalsResourceWithStreamingResponse:
        """
        Goals define event conditions that are tracked and attributed to messaging resources.
        """
        from .resources.goals import GoalsResourceWithStreamingResponse

        return GoalsResourceWithStreamingResponse(self._client.goals)

    @cached_property
    def assets(self) -> assets.AssetsResourceWithStreamingResponse:
        """Assets are uploaded files available to your Knock account."""
        from .resources.assets import AssetsResourceWithStreamingResponse

        return AssetsResourceWithStreamingResponse(self._client.assets)

    @cached_property
    def tags(self) -> tags.TagsResourceWithStreamingResponse:
        """
        Tags are a project-level catalog of labels that can be applied to workflows, partials, guides, and broadcasts.
        """
        from .resources.tags import TagsResourceWithStreamingResponse

        return TagsResourceWithStreamingResponse(self._client.tags)

    @cached_property
    def schemas(self) -> schemas.SchemasResourceWithStreamingResponse:
        from .resources.schemas import SchemasResourceWithStreamingResponse

        return SchemasResourceWithStreamingResponse(self._client.schemas)

    @cached_property
    def preference_center(self) -> preference_center.PreferenceCenterResourceWithStreamingResponse:
        from .resources.preference_center import PreferenceCenterResourceWithStreamingResponse

        return PreferenceCenterResourceWithStreamingResponse(self._client.preference_center)

    @cached_property
    def billing(self) -> billing.BillingResourceWithStreamingResponse:
        """Resources for managing your Knock account."""
        from .resources.billing import BillingResourceWithStreamingResponse

        return BillingResourceWithStreamingResponse(self._client.billing)

    @cached_property
    def preference_categories(self) -> preference_categories.PreferenceCategoriesResourceWithStreamingResponse:
        """
        Preference categories are a project-level catalog of categories that can be applied to workflows and broadcasts.
        """
        from .resources.preference_categories import PreferenceCategoriesResourceWithStreamingResponse

        return PreferenceCategoriesResourceWithStreamingResponse(self._client.preference_categories)

    @cached_property
    def reusable_requests(self) -> reusable_requests.ReusableRequestsResourceWithStreamingResponse:
        """
        Reusable requests are HTTP steps that workflows can link to and share across an account.
        """
        from .resources.reusable_requests import ReusableRequestsResourceWithStreamingResponse

        return ReusableRequestsResourceWithStreamingResponse(self._client.reusable_requests)

    @cached_property
    def audit_logs(self) -> audit_logs.AuditLogsResourceWithStreamingResponse:
        from .resources.audit_logs import AuditLogsResourceWithStreamingResponse

        return AuditLogsResourceWithStreamingResponse(self._client.audit_logs)

    @cached_property
    def webhooks(self) -> webhooks.WebhooksResourceWithStreamingResponse:
        from .resources.webhooks import WebhooksResourceWithStreamingResponse

        return WebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def warehouse_syncs(self) -> warehouse_syncs.WarehouseSyncsResourceWithStreamingResponse:
        """
        Warehouse syncs read rows from a warehouse on a schedule and write them to Knock.
        """
        from .resources.warehouse_syncs import WarehouseSyncsResourceWithStreamingResponse

        return WarehouseSyncsResourceWithStreamingResponse(self._client.warehouse_syncs)

    @cached_property
    def headless_accounts(self) -> headless_accounts.HeadlessAccountsResourceWithStreamingResponse:
        """
        Headless accounts let an agent create a Knock account on its own and hand it to a person to claim.
        """
        from .resources.headless_accounts import HeadlessAccountsResourceWithStreamingResponse

        return HeadlessAccountsResourceWithStreamingResponse(self._client.headless_accounts)

    @cached_property
    def warehouses(self) -> warehouses.WarehousesResourceWithStreamingResponse:
        """Warehouses are the databases in your data warehouse that Knock reads from."""
        from .resources.warehouses import WarehousesResourceWithStreamingResponse

        return WarehousesResourceWithStreamingResponse(self._client.warehouses)

    @cached_property
    def feedback(self) -> feedback.FeedbackResourceWithStreamingResponse:
        """Feedback lets you report bugs, friction, and feature requests to Knock."""
        from .resources.feedback import FeedbackResourceWithStreamingResponse

        return FeedbackResourceWithStreamingResponse(self._client.feedback)

    @cached_property
    def channel_providers(self) -> channel_providers.ChannelProvidersResourceWithStreamingResponse:
        from .resources.channel_providers import ChannelProvidersResourceWithStreamingResponse

        return ChannelProvidersResourceWithStreamingResponse(self._client.channel_providers)

    @cached_property
    def guide_groups(self) -> guide_groups.GuideGroupsResourceWithStreamingResponse:
        """
        Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
        """
        from .resources.guide_groups import GuideGroupsResourceWithStreamingResponse

        return GuideGroupsResourceWithStreamingResponse(self._client.guide_groups)

    @cached_property
    def domains(self) -> domains.DomainsResourceWithStreamingResponse:
        """
        Domains are custom hostnames an account uses in place of Knock's, such as for the hosted preference center.
        """
        from .resources.domains import DomainsResourceWithStreamingResponse

        return DomainsResourceWithStreamingResponse(self._client.domains)

    @cached_property
    def signing_keys(self) -> signing_keys.SigningKeysResourceWithStreamingResponse:
        """
        Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
        """
        from .resources.signing_keys import SigningKeysResourceWithStreamingResponse

        return SigningKeysResourceWithStreamingResponse(self._client.signing_keys)

    @cached_property
    def analytics(self) -> analytics.AnalyticsResourceWithStreamingResponse:
        """
        Analytics report message counts and engagement for the resources in an environment.
        """
        from .resources.analytics import AnalyticsResourceWithStreamingResponse

        return AnalyticsResourceWithStreamingResponse(self._client.analytics)

    @cached_property
    def api_logs(self) -> api_logs.APILogsResourceWithStreamingResponse:
        """
        API logs record the requests made to the Knock API in an environment and the responses they got.
        """
        from .resources.api_logs import APILogsResourceWithStreamingResponse

        return APILogsResourceWithStreamingResponse(self._client.api_logs)


class AsyncKnockMgmtWithStreamedResponse:
    _client: AsyncKnockMgmt

    def __init__(self, client: AsyncKnockMgmt) -> None:
        self._client = client

    @cached_property
    def templates(self) -> templates.AsyncTemplatesResourceWithStreamingResponse:
        from .resources.templates import AsyncTemplatesResourceWithStreamingResponse

        return AsyncTemplatesResourceWithStreamingResponse(self._client.templates)

    @cached_property
    def email_layouts(self) -> email_layouts.AsyncEmailLayoutsResourceWithStreamingResponse:
        """Email layouts wrap your email templates and provide a consistent look and feel."""
        from .resources.email_layouts import AsyncEmailLayoutsResourceWithStreamingResponse

        return AsyncEmailLayoutsResourceWithStreamingResponse(self._client.email_layouts)

    @cached_property
    def commits(self) -> commits.AsyncCommitsResourceWithStreamingResponse:
        """Commits are versioned changes to resources."""
        from .resources.commits import AsyncCommitsResourceWithStreamingResponse

        return AsyncCommitsResourceWithStreamingResponse(self._client.commits)

    @cached_property
    def partials(self) -> partials.AsyncPartialsResourceWithStreamingResponse:
        """Partials allow you to reuse content across templates."""
        from .resources.partials import AsyncPartialsResourceWithStreamingResponse

        return AsyncPartialsResourceWithStreamingResponse(self._client.partials)

    @cached_property
    def translations(self) -> translations.AsyncTranslationsResourceWithStreamingResponse:
        """Translations are per-locale string files that can be used in your templates."""
        from .resources.translations import AsyncTranslationsResourceWithStreamingResponse

        return AsyncTranslationsResourceWithStreamingResponse(self._client.translations)

    @cached_property
    def workflows(self) -> workflows.AsyncWorkflowsResourceWithStreamingResponse:
        from .resources.workflows import AsyncWorkflowsResourceWithStreamingResponse

        return AsyncWorkflowsResourceWithStreamingResponse(self._client.workflows)

    @cached_property
    def message_types(self) -> message_types.AsyncMessageTypesResourceWithStreamingResponse:
        """
        A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
        """
        from .resources.message_types import AsyncMessageTypesResourceWithStreamingResponse

        return AsyncMessageTypesResourceWithStreamingResponse(self._client.message_types)

    @cached_property
    def auth(self) -> auth.AsyncAuthResourceWithStreamingResponse:
        """Resources for managing your Knock account."""
        from .resources.auth import AsyncAuthResourceWithStreamingResponse

        return AsyncAuthResourceWithStreamingResponse(self._client.auth)

    @cached_property
    def api_keys(self) -> api_keys.AsyncAPIKeysResourceWithStreamingResponse:
        """API keys authenticate requests to the Knock API in an environment."""
        from .resources.api_keys import AsyncAPIKeysResourceWithStreamingResponse

        return AsyncAPIKeysResourceWithStreamingResponse(self._client.api_keys)

    @cached_property
    def channel_groups(self) -> channel_groups.AsyncChannelGroupsResourceWithStreamingResponse:
        from .resources.channel_groups import AsyncChannelGroupsResourceWithStreamingResponse

        return AsyncChannelGroupsResourceWithStreamingResponse(self._client.channel_groups)

    @cached_property
    def channels(self) -> channels.AsyncChannelsResourceWithStreamingResponse:
        from .resources.channels import AsyncChannelsResourceWithStreamingResponse

        return AsyncChannelsResourceWithStreamingResponse(self._client.channels)

    @cached_property
    def members(self) -> members.AsyncMembersResourceWithStreamingResponse:
        from .resources.members import AsyncMembersResourceWithStreamingResponse

        return AsyncMembersResourceWithStreamingResponse(self._client.members)

    @cached_property
    def data_sources(self) -> data_sources.AsyncDataSourcesResourceWithStreamingResponse:
        """Sources receive external events that can trigger Knock actions."""
        from .resources.data_sources import AsyncDataSourcesResourceWithStreamingResponse

        return AsyncDataSourcesResourceWithStreamingResponse(self._client.data_sources)

    @cached_property
    def environments(self) -> environments.AsyncEnvironmentsResourceWithStreamingResponse:
        """
        Environments are isolated instances of your account that map to your infrastructure.
        """
        from .resources.environments import AsyncEnvironmentsResourceWithStreamingResponse

        return AsyncEnvironmentsResourceWithStreamingResponse(self._client.environments)

    @cached_property
    def variables(self) -> variables.AsyncVariablesResourceWithStreamingResponse:
        from .resources.variables import AsyncVariablesResourceWithStreamingResponse

        return AsyncVariablesResourceWithStreamingResponse(self._client.variables)

    @cached_property
    def guides(self) -> guides.AsyncGuidesResourceWithStreamingResponse:
        from .resources.guides import AsyncGuidesResourceWithStreamingResponse

        return AsyncGuidesResourceWithStreamingResponse(self._client.guides)

    @cached_property
    def branches(self) -> branches.AsyncBranchesResourceWithStreamingResponse:
        """Branches in Knock are a way to isolate changes to your Knock resources."""
        from .resources.branches import AsyncBranchesResourceWithStreamingResponse

        return AsyncBranchesResourceWithStreamingResponse(self._client.branches)

    @cached_property
    def broadcasts(self) -> broadcasts.AsyncBroadcastsResourceWithStreamingResponse:
        from .resources.broadcasts import AsyncBroadcastsResourceWithStreamingResponse

        return AsyncBroadcastsResourceWithStreamingResponse(self._client.broadcasts)

    @cached_property
    def audiences(self) -> audiences.AsyncAudiencesResourceWithStreamingResponse:
        """Audiences define sets of users that can be targeted for notifications."""
        from .resources.audiences import AsyncAudiencesResourceWithStreamingResponse

        return AsyncAudiencesResourceWithStreamingResponse(self._client.audiences)

    @cached_property
    def goals(self) -> goals.AsyncGoalsResourceWithStreamingResponse:
        """
        Goals define event conditions that are tracked and attributed to messaging resources.
        """
        from .resources.goals import AsyncGoalsResourceWithStreamingResponse

        return AsyncGoalsResourceWithStreamingResponse(self._client.goals)

    @cached_property
    def assets(self) -> assets.AsyncAssetsResourceWithStreamingResponse:
        """Assets are uploaded files available to your Knock account."""
        from .resources.assets import AsyncAssetsResourceWithStreamingResponse

        return AsyncAssetsResourceWithStreamingResponse(self._client.assets)

    @cached_property
    def tags(self) -> tags.AsyncTagsResourceWithStreamingResponse:
        """
        Tags are a project-level catalog of labels that can be applied to workflows, partials, guides, and broadcasts.
        """
        from .resources.tags import AsyncTagsResourceWithStreamingResponse

        return AsyncTagsResourceWithStreamingResponse(self._client.tags)

    @cached_property
    def schemas(self) -> schemas.AsyncSchemasResourceWithStreamingResponse:
        from .resources.schemas import AsyncSchemasResourceWithStreamingResponse

        return AsyncSchemasResourceWithStreamingResponse(self._client.schemas)

    @cached_property
    def preference_center(self) -> preference_center.AsyncPreferenceCenterResourceWithStreamingResponse:
        from .resources.preference_center import AsyncPreferenceCenterResourceWithStreamingResponse

        return AsyncPreferenceCenterResourceWithStreamingResponse(self._client.preference_center)

    @cached_property
    def billing(self) -> billing.AsyncBillingResourceWithStreamingResponse:
        """Resources for managing your Knock account."""
        from .resources.billing import AsyncBillingResourceWithStreamingResponse

        return AsyncBillingResourceWithStreamingResponse(self._client.billing)

    @cached_property
    def preference_categories(self) -> preference_categories.AsyncPreferenceCategoriesResourceWithStreamingResponse:
        """
        Preference categories are a project-level catalog of categories that can be applied to workflows and broadcasts.
        """
        from .resources.preference_categories import AsyncPreferenceCategoriesResourceWithStreamingResponse

        return AsyncPreferenceCategoriesResourceWithStreamingResponse(self._client.preference_categories)

    @cached_property
    def reusable_requests(self) -> reusable_requests.AsyncReusableRequestsResourceWithStreamingResponse:
        """
        Reusable requests are HTTP steps that workflows can link to and share across an account.
        """
        from .resources.reusable_requests import AsyncReusableRequestsResourceWithStreamingResponse

        return AsyncReusableRequestsResourceWithStreamingResponse(self._client.reusable_requests)

    @cached_property
    def audit_logs(self) -> audit_logs.AsyncAuditLogsResourceWithStreamingResponse:
        from .resources.audit_logs import AsyncAuditLogsResourceWithStreamingResponse

        return AsyncAuditLogsResourceWithStreamingResponse(self._client.audit_logs)

    @cached_property
    def webhooks(self) -> webhooks.AsyncWebhooksResourceWithStreamingResponse:
        from .resources.webhooks import AsyncWebhooksResourceWithStreamingResponse

        return AsyncWebhooksResourceWithStreamingResponse(self._client.webhooks)

    @cached_property
    def warehouse_syncs(self) -> warehouse_syncs.AsyncWarehouseSyncsResourceWithStreamingResponse:
        """
        Warehouse syncs read rows from a warehouse on a schedule and write them to Knock.
        """
        from .resources.warehouse_syncs import AsyncWarehouseSyncsResourceWithStreamingResponse

        return AsyncWarehouseSyncsResourceWithStreamingResponse(self._client.warehouse_syncs)

    @cached_property
    def headless_accounts(self) -> headless_accounts.AsyncHeadlessAccountsResourceWithStreamingResponse:
        """
        Headless accounts let an agent create a Knock account on its own and hand it to a person to claim.
        """
        from .resources.headless_accounts import AsyncHeadlessAccountsResourceWithStreamingResponse

        return AsyncHeadlessAccountsResourceWithStreamingResponse(self._client.headless_accounts)

    @cached_property
    def warehouses(self) -> warehouses.AsyncWarehousesResourceWithStreamingResponse:
        """Warehouses are the databases in your data warehouse that Knock reads from."""
        from .resources.warehouses import AsyncWarehousesResourceWithStreamingResponse

        return AsyncWarehousesResourceWithStreamingResponse(self._client.warehouses)

    @cached_property
    def feedback(self) -> feedback.AsyncFeedbackResourceWithStreamingResponse:
        """Feedback lets you report bugs, friction, and feature requests to Knock."""
        from .resources.feedback import AsyncFeedbackResourceWithStreamingResponse

        return AsyncFeedbackResourceWithStreamingResponse(self._client.feedback)

    @cached_property
    def channel_providers(self) -> channel_providers.AsyncChannelProvidersResourceWithStreamingResponse:
        from .resources.channel_providers import AsyncChannelProvidersResourceWithStreamingResponse

        return AsyncChannelProvidersResourceWithStreamingResponse(self._client.channel_providers)

    @cached_property
    def guide_groups(self) -> guide_groups.AsyncGuideGroupsResourceWithStreamingResponse:
        """
        Guides let you define in-app guides that can be displayed to users based on priority and other conditions.
        """
        from .resources.guide_groups import AsyncGuideGroupsResourceWithStreamingResponse

        return AsyncGuideGroupsResourceWithStreamingResponse(self._client.guide_groups)

    @cached_property
    def domains(self) -> domains.AsyncDomainsResourceWithStreamingResponse:
        """
        Domains are custom hostnames an account uses in place of Knock's, such as for the hosted preference center.
        """
        from .resources.domains import AsyncDomainsResourceWithStreamingResponse

        return AsyncDomainsResourceWithStreamingResponse(self._client.domains)

    @cached_property
    def signing_keys(self) -> signing_keys.AsyncSigningKeysResourceWithStreamingResponse:
        """
        Signing keys are used to sign user tokens for an environment when enhanced security mode is enabled.
        """
        from .resources.signing_keys import AsyncSigningKeysResourceWithStreamingResponse

        return AsyncSigningKeysResourceWithStreamingResponse(self._client.signing_keys)

    @cached_property
    def analytics(self) -> analytics.AsyncAnalyticsResourceWithStreamingResponse:
        """
        Analytics report message counts and engagement for the resources in an environment.
        """
        from .resources.analytics import AsyncAnalyticsResourceWithStreamingResponse

        return AsyncAnalyticsResourceWithStreamingResponse(self._client.analytics)

    @cached_property
    def api_logs(self) -> api_logs.AsyncAPILogsResourceWithStreamingResponse:
        """
        API logs record the requests made to the Knock API in an environment and the responses they got.
        """
        from .resources.api_logs import AsyncAPILogsResourceWithStreamingResponse

        return AsyncAPILogsResourceWithStreamingResponse(self._client.api_logs)


Client = KnockMgmt

AsyncClient = AsyncKnockMgmt

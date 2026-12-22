# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    EmailLayout,
    EmailLayoutDeleteResponse,
    EmailLayoutUpsertResponse,
    EmailLayoutDefaultResponse,
    EmailLayoutDiscardResponse,
    EmailLayoutPreviewResponse,
    EmailLayoutValidateResponse,
    EmailLayoutUnarchiveResponse,
)
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEmailLayouts:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.retrieve(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayout, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.retrieve(
            email_layout_key="email_layout_key",
            annotate=True,
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
        )
        assert_matches_type(EmailLayout, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.retrieve(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayout, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.retrieve(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayout, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.retrieve(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.list()
        assert_matches_type(SyncEntriesCursor[EmailLayout], email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.list(
            after="after",
            annotate=True,
            before="before",
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
            limit=0,
        )
        assert_matches_type(SyncEntriesCursor[EmailLayout], email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(SyncEntriesCursor[EmailLayout], email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(SyncEntriesCursor[EmailLayout], email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.delete(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.delete(
            email_layout_key="email_layout_key",
            environment="development",
        )
        assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.delete(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.delete(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.delete(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_default(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.default(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_default_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.default(
            email_layout_key="email_layout_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_default(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.default(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_default(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.default(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_default(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.default(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_discard(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.discard(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_discard_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.discard(
            email_layout_key="email_layout_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_discard(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.discard(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_discard(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.discard(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_discard(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.discard(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_preview(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
            },
            recipient="user_123",
        )
        assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_preview_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
                "branding_overrides": {
                    "dark_icon_url": "https://cdn.example.com/icon-dark.png",
                    "dark_logo_url": "https://cdn.example.com/logo-dark.png",
                    "dark_primary_color": "#1A1A2E",
                    "dark_primary_color_contrast": "#FFFFFF",
                    "icon_url": "https://cdn.example.com/icon-light.png",
                    "logo_url": "https://cdn.example.com/logo-light.png",
                    "primary_color": "#4F46E5",
                    "primary_color_contrast": "#FFFFFF",
                    "primary_text_color": "#111827",
                    "secondary_text_color": "#6B7280",
                },
                "footer_links": [
                    {
                        "text": "Example",
                        "url": "http://example.com",
                    }
                ],
                "is_mjml": True,
            },
            recipient="user_123",
            branch="feature-branch",
            environment="development",
            actor={
                "id": "project_1",
                "collection": "projects",
            },
            data={"order_id": "bar"},
            tenant="tenant",
            workflow={
                "key": "key",
                "categories": ["string"],
            },
        )
        assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_preview(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
            },
            recipient="user_123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_preview(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
            },
            recipient="user_123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unarchive(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.unarchive(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unarchive_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.unarchive(
            email_layout_key="email_layout_key",
            environment="development",
        )
        assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_unarchive(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.unarchive(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_unarchive(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.unarchive(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_unarchive(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.unarchive(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )
        assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
                "branding_overrides": {
                    "dark_icon_url": "https://cdn.example.com/icon-dark.png",
                    "dark_logo_url": "https://cdn.example.com/logo-dark.png",
                    "dark_primary_color": "#1A1A2E",
                    "dark_primary_color_contrast": "#FFFFFF",
                    "icon_url": "https://cdn.example.com/icon-light.png",
                    "logo_url": "https://cdn.example.com/logo-light.png",
                    "primary_color": "#4F46E5",
                    "primary_color_contrast": "#FFFFFF",
                    "primary_text_color": "#111827",
                    "secondary_text_color": "#6B7280",
                },
                "footer_links": [
                    {
                        "text": "Example",
                        "url": "http://example.com",
                    }
                ],
                "is_mjml": True,
            },
            allow_empty=True,
            annotate=True,
            branch="feature-branch",
            commit=True,
            commit_message="commit_message",
            environment="development",
            force=True,
        )
        assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.upsert(
                email_layout_key="",
                email_layout={
                    "html_layout": "<html><body>Hello, world!</body></html>",
                    "name": "Transactional",
                    "text_layout": "Hello, world!",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )
        assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_with_all_params(self, client: KnockMgmt) -> None:
        email_layout = client.email_layouts.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
                "branding_overrides": {
                    "dark_icon_url": "https://cdn.example.com/icon-dark.png",
                    "dark_logo_url": "https://cdn.example.com/logo-dark.png",
                    "dark_primary_color": "#1A1A2E",
                    "dark_primary_color_contrast": "#FFFFFF",
                    "icon_url": "https://cdn.example.com/icon-light.png",
                    "logo_url": "https://cdn.example.com/logo-light.png",
                    "primary_color": "#4F46E5",
                    "primary_color_contrast": "#FFFFFF",
                    "primary_text_color": "#111827",
                    "secondary_text_color": "#6B7280",
                },
                "footer_links": [
                    {
                        "text": "Example",
                        "url": "http://example.com",
                    }
                ],
                "is_mjml": True,
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate(self, client: KnockMgmt) -> None:
        response = client.email_layouts.with_raw_response.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = response.parse()
        assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate(self, client: KnockMgmt) -> None:
        with client.email_layouts.with_streaming_response.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = response.parse()
            assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_validate(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            client.email_layouts.with_raw_response.validate(
                email_layout_key="",
                email_layout={
                    "html_layout": "<html><body>Hello, world!</body></html>",
                    "name": "Transactional",
                    "text_layout": "Hello, world!",
                },
            )


class TestAsyncEmailLayouts:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.retrieve(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayout, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.retrieve(
            email_layout_key="email_layout_key",
            annotate=True,
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
        )
        assert_matches_type(EmailLayout, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.retrieve(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayout, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.retrieve(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayout, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.retrieve(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.list()
        assert_matches_type(AsyncEntriesCursor[EmailLayout], email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.list(
            after="after",
            annotate=True,
            before="before",
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
            limit=0,
        )
        assert_matches_type(AsyncEntriesCursor[EmailLayout], email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(AsyncEntriesCursor[EmailLayout], email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(AsyncEntriesCursor[EmailLayout], email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.delete(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.delete(
            email_layout_key="email_layout_key",
            environment="development",
        )
        assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.delete(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.delete(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutDeleteResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.delete(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_default(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.default(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_default_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.default(
            email_layout_key="email_layout_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_default(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.default(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_default(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.default(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutDefaultResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_default(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.default(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_discard(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.discard(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_discard_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.discard(
            email_layout_key="email_layout_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_discard(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.discard(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_discard(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.discard(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutDiscardResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_discard(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.discard(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_preview(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
            },
            recipient="user_123",
        )
        assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_preview_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
                "branding_overrides": {
                    "dark_icon_url": "https://cdn.example.com/icon-dark.png",
                    "dark_logo_url": "https://cdn.example.com/logo-dark.png",
                    "dark_primary_color": "#1A1A2E",
                    "dark_primary_color_contrast": "#FFFFFF",
                    "icon_url": "https://cdn.example.com/icon-light.png",
                    "logo_url": "https://cdn.example.com/logo-light.png",
                    "primary_color": "#4F46E5",
                    "primary_color_contrast": "#FFFFFF",
                    "primary_text_color": "#111827",
                    "secondary_text_color": "#6B7280",
                },
                "footer_links": [
                    {
                        "text": "Example",
                        "url": "http://example.com",
                    }
                ],
                "is_mjml": True,
            },
            recipient="user_123",
            branch="feature-branch",
            environment="development",
            actor={
                "id": "project_1",
                "collection": "projects",
            },
            data={"order_id": "bar"},
            tenant="tenant",
            workflow={
                "key": "key",
                "categories": ["string"],
            },
        )
        assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_preview(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
            },
            recipient="user_123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_preview(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.preview(
            email_layout={
                "html_layout": "<html><body>Hello {{ recipient.name }}! {{ content }}</body></html>",
                "name": "Transactional",
                "text_layout": "Hello {{ recipient.name }}! {{ content }}",
            },
            recipient="user_123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutPreviewResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.unarchive(
            email_layout_key="email_layout_key",
        )
        assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unarchive_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.unarchive(
            email_layout_key="email_layout_key",
            environment="development",
        )
        assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.unarchive(
            email_layout_key="email_layout_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.unarchive(
            email_layout_key="email_layout_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutUnarchiveResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.unarchive(
                email_layout_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )
        assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
                "branding_overrides": {
                    "dark_icon_url": "https://cdn.example.com/icon-dark.png",
                    "dark_logo_url": "https://cdn.example.com/logo-dark.png",
                    "dark_primary_color": "#1A1A2E",
                    "dark_primary_color_contrast": "#FFFFFF",
                    "icon_url": "https://cdn.example.com/icon-light.png",
                    "logo_url": "https://cdn.example.com/logo-light.png",
                    "primary_color": "#4F46E5",
                    "primary_color_contrast": "#FFFFFF",
                    "primary_text_color": "#111827",
                    "secondary_text_color": "#6B7280",
                },
                "footer_links": [
                    {
                        "text": "Example",
                        "url": "http://example.com",
                    }
                ],
                "is_mjml": True,
            },
            allow_empty=True,
            annotate=True,
            branch="feature-branch",
            commit=True,
            commit_message="commit_message",
            environment="development",
            force=True,
        )
        assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.upsert(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutUpsertResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.upsert(
                email_layout_key="",
                email_layout={
                    "html_layout": "<html><body>Hello, world!</body></html>",
                    "name": "Transactional",
                    "text_layout": "Hello, world!",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )
        assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        email_layout = await async_client.email_layouts.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
                "branding_overrides": {
                    "dark_icon_url": "https://cdn.example.com/icon-dark.png",
                    "dark_logo_url": "https://cdn.example.com/logo-dark.png",
                    "dark_primary_color": "#1A1A2E",
                    "dark_primary_color_contrast": "#FFFFFF",
                    "icon_url": "https://cdn.example.com/icon-light.png",
                    "logo_url": "https://cdn.example.com/logo-light.png",
                    "primary_color": "#4F46E5",
                    "primary_color_contrast": "#FFFFFF",
                    "primary_text_color": "#111827",
                    "secondary_text_color": "#6B7280",
                },
                "footer_links": [
                    {
                        "text": "Example",
                        "url": "http://example.com",
                    }
                ],
                "is_mjml": True,
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.email_layouts.with_raw_response.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        email_layout = await response.parse()
        assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.email_layouts.with_streaming_response.validate(
            email_layout_key="email_layout_key",
            email_layout={
                "html_layout": "<html><body>Hello, world!</body></html>",
                "name": "Transactional",
                "text_layout": "Hello, world!",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            email_layout = await response.parse()
            assert_matches_type(EmailLayoutValidateResponse, email_layout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_validate(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `email_layout_key` but received ''"):
            await async_client.email_layouts.with_raw_response.validate(
                email_layout_key="",
                email_layout={
                    "html_layout": "<html><body>Hello, world!</body></html>",
                    "name": "Transactional",
                    "text_layout": "Hello, world!",
                },
            )

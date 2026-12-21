# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    Partial,
    PartialDeleteResponse,
    PartialUpsertResponse,
    PartialDiscardResponse,
    PartialPreviewResponse,
    PartialValidateResponse,
    PartialUnarchiveResponse,
)
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPartials:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        partial = client.partials.retrieve(
            partial_key="partial_key",
        )
        assert_matches_type(Partial, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.retrieve(
            partial_key="partial_key",
            annotate=True,
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
        )
        assert_matches_type(Partial, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.retrieve(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(Partial, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.retrieve(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(Partial, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            client.partials.with_raw_response.retrieve(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        partial = client.partials.list()
        assert_matches_type(SyncEntriesCursor[Partial], partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.list(
            after="after",
            annotate=True,
            before="before",
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
            limit=0,
        )
        assert_matches_type(SyncEntriesCursor[Partial], partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(SyncEntriesCursor[Partial], partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(SyncEntriesCursor[Partial], partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: KnockMgmt) -> None:
        partial = client.partials.delete(
            partial_key="partial_key",
        )
        assert_matches_type(PartialDeleteResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.delete(
            partial_key="partial_key",
            environment="development",
        )
        assert_matches_type(PartialDeleteResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.delete(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(PartialDeleteResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.delete(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(PartialDeleteResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            client.partials.with_raw_response.delete(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_discard(self, client: KnockMgmt) -> None:
        partial = client.partials.discard(
            partial_key="partial_key",
        )
        assert_matches_type(PartialDiscardResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_discard_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.discard(
            partial_key="partial_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(PartialDiscardResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_discard(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.discard(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(PartialDiscardResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_discard(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.discard(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(PartialDiscardResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_discard(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            client.partials.with_raw_response.discard(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_preview(self, client: KnockMgmt) -> None:
        partial = client.partials.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )
        assert_matches_type(PartialPreviewResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_preview_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
                "description": "This is a test partial",
                "icon_name": "icon_name",
                "input_schema": [
                    {
                        "key": "text_field",
                        "label": "My text field",
                        "type": "text",
                        "settings": {
                            "default": "A placeholder",
                            "description": "A description of the text field",
                            "max_length": 100,
                            "min_length": 10,
                            "placeholder": "A placeholder for the field.",
                            "required": True,
                        },
                    }
                ],
                "tags": ["string"],
                "visual_block_enabled": True,
            },
            branch="feature-branch",
            environment="development",
            data={"name": "bar"},
            layout={"key": "key"},
        )
        assert_matches_type(PartialPreviewResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_preview(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(PartialPreviewResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_preview(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(PartialPreviewResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unarchive(self, client: KnockMgmt) -> None:
        partial = client.partials.unarchive(
            partial_key="partial_key",
        )
        assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unarchive_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.unarchive(
            partial_key="partial_key",
            environment="development",
        )
        assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_unarchive(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.unarchive(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_unarchive(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.unarchive(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_unarchive(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            client.partials.with_raw_response.unarchive(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert(self, client: KnockMgmt) -> None:
        partial = client.partials.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )
        assert_matches_type(PartialUpsertResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
                "description": "This is a test partial",
                "icon_name": "icon_name",
                "input_schema": [
                    {
                        "key": "text_field",
                        "label": "My text field",
                        "type": "text",
                        "settings": {
                            "default": "A placeholder",
                            "description": "A description of the text field",
                            "max_length": 100,
                            "min_length": 10,
                            "placeholder": "A placeholder for the field.",
                            "required": True,
                        },
                    }
                ],
                "tags": ["string"],
                "visual_block_enabled": True,
            },
            allow_empty=True,
            annotate=True,
            branch="feature-branch",
            commit=True,
            commit_message="commit_message",
            environment="development",
            force=True,
        )
        assert_matches_type(PartialUpsertResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(PartialUpsertResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(PartialUpsertResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            client.partials.with_raw_response.upsert(
                partial_key="",
                partial={
                    "content": "<p>Hello, world!</p>",
                    "name": "My Partial",
                    "type": "html",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate(self, client: KnockMgmt) -> None:
        partial = client.partials.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )
        assert_matches_type(PartialValidateResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_with_all_params(self, client: KnockMgmt) -> None:
        partial = client.partials.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
                "description": "This is a test partial",
                "icon_name": "icon_name",
                "input_schema": [
                    {
                        "key": "text_field",
                        "label": "My text field",
                        "type": "text",
                        "settings": {
                            "default": "A placeholder",
                            "description": "A description of the text field",
                            "max_length": 100,
                            "min_length": 10,
                            "placeholder": "A placeholder for the field.",
                            "required": True,
                        },
                    }
                ],
                "tags": ["string"],
                "visual_block_enabled": True,
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(PartialValidateResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate(self, client: KnockMgmt) -> None:
        response = client.partials.with_raw_response.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = response.parse()
        assert_matches_type(PartialValidateResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate(self, client: KnockMgmt) -> None:
        with client.partials.with_streaming_response.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = response.parse()
            assert_matches_type(PartialValidateResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_validate(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            client.partials.with_raw_response.validate(
                partial_key="",
                partial={
                    "content": "<p>Hello, world!</p>",
                    "name": "My Partial",
                    "type": "html",
                },
            )


class TestAsyncPartials:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.retrieve(
            partial_key="partial_key",
        )
        assert_matches_type(Partial, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.retrieve(
            partial_key="partial_key",
            annotate=True,
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
        )
        assert_matches_type(Partial, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.retrieve(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(Partial, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.retrieve(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(Partial, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            await async_client.partials.with_raw_response.retrieve(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.list()
        assert_matches_type(AsyncEntriesCursor[Partial], partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.list(
            after="after",
            annotate=True,
            before="before",
            branch="feature-branch",
            environment="development",
            hide_uncommitted_changes=True,
            limit=0,
        )
        assert_matches_type(AsyncEntriesCursor[Partial], partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(AsyncEntriesCursor[Partial], partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(AsyncEntriesCursor[Partial], partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.delete(
            partial_key="partial_key",
        )
        assert_matches_type(PartialDeleteResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.delete(
            partial_key="partial_key",
            environment="development",
        )
        assert_matches_type(PartialDeleteResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.delete(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(PartialDeleteResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.delete(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(PartialDeleteResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            await async_client.partials.with_raw_response.delete(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_discard(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.discard(
            partial_key="partial_key",
        )
        assert_matches_type(PartialDiscardResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_discard_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.discard(
            partial_key="partial_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(PartialDiscardResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_discard(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.discard(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(PartialDiscardResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_discard(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.discard(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(PartialDiscardResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_discard(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            await async_client.partials.with_raw_response.discard(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_preview(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )
        assert_matches_type(PartialPreviewResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_preview_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
                "description": "This is a test partial",
                "icon_name": "icon_name",
                "input_schema": [
                    {
                        "key": "text_field",
                        "label": "My text field",
                        "type": "text",
                        "settings": {
                            "default": "A placeholder",
                            "description": "A description of the text field",
                            "max_length": 100,
                            "min_length": 10,
                            "placeholder": "A placeholder for the field.",
                            "required": True,
                        },
                    }
                ],
                "tags": ["string"],
                "visual_block_enabled": True,
            },
            branch="feature-branch",
            environment="development",
            data={"name": "bar"},
            layout={"key": "key"},
        )
        assert_matches_type(PartialPreviewResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_preview(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(PartialPreviewResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_preview(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.preview(
            partial={
                "content": "<p>Hello, {{ name }}!</p>",
                "name": "My Partial",
                "type": "html",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(PartialPreviewResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.unarchive(
            partial_key="partial_key",
        )
        assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unarchive_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.unarchive(
            partial_key="partial_key",
            environment="development",
        )
        assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.unarchive(
            partial_key="partial_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.unarchive(
            partial_key="partial_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(PartialUnarchiveResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            await async_client.partials.with_raw_response.unarchive(
                partial_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )
        assert_matches_type(PartialUpsertResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
                "description": "This is a test partial",
                "icon_name": "icon_name",
                "input_schema": [
                    {
                        "key": "text_field",
                        "label": "My text field",
                        "type": "text",
                        "settings": {
                            "default": "A placeholder",
                            "description": "A description of the text field",
                            "max_length": 100,
                            "min_length": 10,
                            "placeholder": "A placeholder for the field.",
                            "required": True,
                        },
                    }
                ],
                "tags": ["string"],
                "visual_block_enabled": True,
            },
            allow_empty=True,
            annotate=True,
            branch="feature-branch",
            commit=True,
            commit_message="commit_message",
            environment="development",
            force=True,
        )
        assert_matches_type(PartialUpsertResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(PartialUpsertResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.upsert(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(PartialUpsertResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            await async_client.partials.with_raw_response.upsert(
                partial_key="",
                partial={
                    "content": "<p>Hello, world!</p>",
                    "name": "My Partial",
                    "type": "html",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )
        assert_matches_type(PartialValidateResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        partial = await async_client.partials.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
                "description": "This is a test partial",
                "icon_name": "icon_name",
                "input_schema": [
                    {
                        "key": "text_field",
                        "label": "My text field",
                        "type": "text",
                        "settings": {
                            "default": "A placeholder",
                            "description": "A description of the text field",
                            "max_length": 100,
                            "min_length": 10,
                            "placeholder": "A placeholder for the field.",
                            "required": True,
                        },
                    }
                ],
                "tags": ["string"],
                "visual_block_enabled": True,
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(PartialValidateResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.partials.with_raw_response.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        partial = await response.parse()
        assert_matches_type(PartialValidateResponse, partial, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.partials.with_streaming_response.validate(
            partial_key="partial_key",
            partial={
                "content": "<p>Hello, world!</p>",
                "name": "My Partial",
                "type": "html",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            partial = await response.parse()
            assert_matches_type(PartialValidateResponse, partial, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_validate(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `partial_key` but received ''"):
            await async_client.partials.with_raw_response.validate(
                partial_key="",
                partial={
                    "content": "<p>Hello, world!</p>",
                    "name": "My Partial",
                    "type": "html",
                },
            )

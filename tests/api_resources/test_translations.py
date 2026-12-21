# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    Translation,
    TranslationDeleteResponse,
    TranslationUpsertResponse,
    TranslationDiscardResponse,
    TranslationRetrieveResponse,
    TranslationValidateResponse,
    TranslationUnarchiveResponse,
)
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTranslations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        translation = client.translations.retrieve(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.retrieve(
            locale_code="locale_code",
            annotate=True,
            branch="feature-branch",
            environment="development",
            format="json",
            hide_uncommitted_changes=True,
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.retrieve(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.retrieve(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            client.translations.with_raw_response.retrieve(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        translation = client.translations.list()
        assert_matches_type(SyncEntriesCursor[Translation], translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.list(
            after="after",
            annotate=True,
            before="before",
            branch="feature-branch",
            environment="development",
            format="json",
            hide_uncommitted_changes=True,
            limit=0,
            locale_code="locale_code",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(SyncEntriesCursor[Translation], translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(SyncEntriesCursor[Translation], translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(SyncEntriesCursor[Translation], translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: KnockMgmt) -> None:
        translation = client.translations.delete(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.delete(
            locale_code="locale_code",
            environment="development",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.delete(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.delete(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            client.translations.with_raw_response.delete(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_discard(self, client: KnockMgmt) -> None:
        translation = client.translations.discard(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_discard_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.discard(
            locale_code="locale_code",
            branch="feature-branch",
            environment="development",
            format="json",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_discard(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.discard(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_discard(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.discard(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_discard(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            client.translations.with_raw_response.discard(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unarchive(self, client: KnockMgmt) -> None:
        translation = client.translations.unarchive(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unarchive_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.unarchive(
            locale_code="locale_code",
            environment="development",
            format="json",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_unarchive(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.unarchive(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_unarchive(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.unarchive(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_unarchive(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            client.translations.with_raw_response.unarchive(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert(self, client: KnockMgmt) -> None:
        translation = client.translations.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )
        assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upsert_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
            allow_empty=True,
            annotate=True,
            branch="feature-branch",
            commit=True,
            commit_message="commit_message",
            environment="development",
            force=True,
            format="json",
            tenant="tenant",
        )
        assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upsert(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upsert(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_upsert(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            client.translations.with_raw_response.upsert(
                locale_code="",
                namespace="namespace",
                translation={
                    "content": '{"hello":"Hello, world!"}',
                    "format": "json",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate(self, client: KnockMgmt) -> None:
        translation = client.translations.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )
        assert_matches_type(TranslationValidateResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_with_all_params(self, client: KnockMgmt) -> None:
        translation = client.translations.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(TranslationValidateResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate(self, client: KnockMgmt) -> None:
        response = client.translations.with_raw_response.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = response.parse()
        assert_matches_type(TranslationValidateResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate(self, client: KnockMgmt) -> None:
        with client.translations.with_streaming_response.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = response.parse()
            assert_matches_type(TranslationValidateResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_validate(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            client.translations.with_raw_response.validate(
                locale_code="",
                translation={
                    "content": '{"hello":"Hello, world!"}',
                    "format": "json",
                },
            )


class TestAsyncTranslations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.retrieve(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.retrieve(
            locale_code="locale_code",
            annotate=True,
            branch="feature-branch",
            environment="development",
            format="json",
            hide_uncommitted_changes=True,
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.retrieve(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.retrieve(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(TranslationRetrieveResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            await async_client.translations.with_raw_response.retrieve(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.list()
        assert_matches_type(AsyncEntriesCursor[Translation], translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.list(
            after="after",
            annotate=True,
            before="before",
            branch="feature-branch",
            environment="development",
            format="json",
            hide_uncommitted_changes=True,
            limit=0,
            locale_code="locale_code",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(AsyncEntriesCursor[Translation], translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(AsyncEntriesCursor[Translation], translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(AsyncEntriesCursor[Translation], translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.delete(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.delete(
            locale_code="locale_code",
            environment="development",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.delete(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.delete(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(TranslationDeleteResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            await async_client.translations.with_raw_response.delete(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_discard(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.discard(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_discard_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.discard(
            locale_code="locale_code",
            branch="feature-branch",
            environment="development",
            format="json",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_discard(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.discard(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_discard(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.discard(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(TranslationDiscardResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_discard(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            await async_client.translations.with_raw_response.discard(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.unarchive(
            locale_code="locale_code",
        )
        assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unarchive_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.unarchive(
            locale_code="locale_code",
            environment="development",
            format="json",
            namespace="namespace",
            tenant="tenant",
        )
        assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.unarchive(
            locale_code="locale_code",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.unarchive(
            locale_code="locale_code",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(TranslationUnarchiveResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_unarchive(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            await async_client.translations.with_raw_response.unarchive(
                locale_code="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )
        assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upsert_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
            allow_empty=True,
            annotate=True,
            branch="feature-branch",
            commit=True,
            commit_message="commit_message",
            environment="development",
            force=True,
            format="json",
            tenant="tenant",
        )
        assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upsert(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upsert(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.upsert(
            locale_code="locale_code",
            namespace="namespace",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(TranslationUpsertResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_upsert(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            await async_client.translations.with_raw_response.upsert(
                locale_code="",
                namespace="namespace",
                translation={
                    "content": '{"hello":"Hello, world!"}',
                    "format": "json",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )
        assert_matches_type(TranslationValidateResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        translation = await async_client.translations.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(TranslationValidateResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.translations.with_raw_response.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        translation = await response.parse()
        assert_matches_type(TranslationValidateResponse, translation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.translations.with_streaming_response.validate(
            locale_code="locale_code",
            translation={
                "content": '{"hello":"Hello, world!"}',
                "format": "json",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            translation = await response.parse()
            assert_matches_type(TranslationValidateResponse, translation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_validate(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `locale_code` but received ''"):
            await async_client.translations.with_raw_response.validate(
                locale_code="",
                translation={
                    "content": '{"hello":"Hello, world!"}',
                    "format": "json",
                },
            )

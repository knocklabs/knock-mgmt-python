# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import SigningKey
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSigningKeys:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: KnockMgmt) -> None:
        signing_key = client.signing_keys.create(
            environment="development",
        )
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: KnockMgmt) -> None:
        signing_key = client.signing_keys.create(
            environment="development",
            public_key="-----BEGIN PUBLIC KEY-----\nMIICIjANBgkq...\n-----END PUBLIC KEY-----\n",
        )
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: KnockMgmt) -> None:
        response = client.signing_keys.with_raw_response.create(
            environment="development",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = response.parse()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: KnockMgmt) -> None:
        with client.signing_keys.with_streaming_response.create(
            environment="development",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = response.parse()
            assert_matches_type(SigningKey, signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        signing_key = client.signing_keys.list()
        assert_matches_type(SyncEntriesCursor[SigningKey], signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        signing_key = client.signing_keys.list(
            after="after",
            before="before",
            environment="development",
            limit=0,
        )
        assert_matches_type(SyncEntriesCursor[SigningKey], signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.signing_keys.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = response.parse()
        assert_matches_type(SyncEntriesCursor[SigningKey], signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.signing_keys.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = response.parse()
            assert_matches_type(SyncEntriesCursor[SigningKey], signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSigningKeys:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncKnockMgmt) -> None:
        signing_key = await async_client.signing_keys.create(
            environment="development",
        )
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        signing_key = await async_client.signing_keys.create(
            environment="development",
            public_key="-----BEGIN PUBLIC KEY-----\nMIICIjANBgkq...\n-----END PUBLIC KEY-----\n",
        )
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.signing_keys.with_raw_response.create(
            environment="development",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = await response.parse()
        assert_matches_type(SigningKey, signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.signing_keys.with_streaming_response.create(
            environment="development",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = await response.parse()
            assert_matches_type(SigningKey, signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        signing_key = await async_client.signing_keys.list()
        assert_matches_type(AsyncEntriesCursor[SigningKey], signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        signing_key = await async_client.signing_keys.list(
            after="after",
            before="before",
            environment="development",
            limit=0,
        )
        assert_matches_type(AsyncEntriesCursor[SigningKey], signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.signing_keys.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        signing_key = await response.parse()
        assert_matches_type(AsyncEntriesCursor[SigningKey], signing_key, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.signing_keys.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            signing_key = await response.parse()
            assert_matches_type(AsyncEntriesCursor[SigningKey], signing_key, path=["response"])

        assert cast(Any, response.is_closed) is True

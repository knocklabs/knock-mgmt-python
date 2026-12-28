# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    Warehouse,
    WarehouseTestResponse,
    WarehouseDeleteResponse,
    WarehouseUpdateResponse,
)
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWarehouses:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.retrieve(
            warehouse_key="warehouse_key",
        )
        assert_matches_type(Warehouse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.retrieve(
            warehouse_key="warehouse_key",
            environment="development",
        )
        assert_matches_type(Warehouse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.warehouses.with_raw_response.retrieve(
            warehouse_key="warehouse_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = response.parse()
        assert_matches_type(Warehouse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.warehouses.with_streaming_response.retrieve(
            warehouse_key="warehouse_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = response.parse()
            assert_matches_type(Warehouse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            client.warehouses.with_raw_response.retrieve(
                warehouse_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.update(
            warehouse_key="warehouse_key",
            warehouse={},
        )
        assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.update(
            warehouse_key="warehouse_key",
            warehouse={
                "connection_settings": {
                    "cluster_identifier": "analytics",
                    "database": "ANALYTICS",
                    "host": "acme.snowflakecomputing.com",
                    "iam_role_arn": "arn:aws:iam::123456789012:role/knock",
                    "port": 5439,
                    "region": "us-east-2",
                    "ssh_public_key": "ssh_public_key",
                    "ssh_tunnel_host": "ssh_tunnel_host",
                    "ssh_tunnel_port": 0,
                    "ssh_tunnel_username": "ssh_tunnel_username",
                    "username": "KNOCK",
                },
                "name": "Analytics",
                "type": "snowflake",
            },
            environment="development",
        )
        assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: KnockMgmt) -> None:
        response = client.warehouses.with_raw_response.update(
            warehouse_key="warehouse_key",
            warehouse={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = response.parse()
        assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: KnockMgmt) -> None:
        with client.warehouses.with_streaming_response.update(
            warehouse_key="warehouse_key",
            warehouse={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = response.parse()
            assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            client.warehouses.with_raw_response.update(
                warehouse_key="",
                warehouse={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.list()
        assert_matches_type(SyncEntriesCursor[Warehouse], warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.list(
            after="after",
            before="before",
            environment="development",
            limit=0,
        )
        assert_matches_type(SyncEntriesCursor[Warehouse], warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.warehouses.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = response.parse()
        assert_matches_type(SyncEntriesCursor[Warehouse], warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.warehouses.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = response.parse()
            assert_matches_type(SyncEntriesCursor[Warehouse], warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.delete(
            warehouse_key="warehouse_key",
        )
        assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.delete(
            warehouse_key="warehouse_key",
            environment="development",
        )
        assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: KnockMgmt) -> None:
        response = client.warehouses.with_raw_response.delete(
            warehouse_key="warehouse_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = response.parse()
        assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: KnockMgmt) -> None:
        with client.warehouses.with_streaming_response.delete(
            warehouse_key="warehouse_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = response.parse()
            assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            client.warehouses.with_raw_response.delete(
                warehouse_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_test(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.test(
            warehouse_key="warehouse_key",
        )
        assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_test_with_all_params(self, client: KnockMgmt) -> None:
        warehouse = client.warehouses.test(
            warehouse_key="warehouse_key",
            environment="development",
        )
        assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_test(self, client: KnockMgmt) -> None:
        response = client.warehouses.with_raw_response.test(
            warehouse_key="warehouse_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = response.parse()
        assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_test(self, client: KnockMgmt) -> None:
        with client.warehouses.with_streaming_response.test(
            warehouse_key="warehouse_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = response.parse()
            assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_test(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            client.warehouses.with_raw_response.test(
                warehouse_key="",
            )


class TestAsyncWarehouses:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.retrieve(
            warehouse_key="warehouse_key",
        )
        assert_matches_type(Warehouse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.retrieve(
            warehouse_key="warehouse_key",
            environment="development",
        )
        assert_matches_type(Warehouse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.warehouses.with_raw_response.retrieve(
            warehouse_key="warehouse_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = await response.parse()
        assert_matches_type(Warehouse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.warehouses.with_streaming_response.retrieve(
            warehouse_key="warehouse_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = await response.parse()
            assert_matches_type(Warehouse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            await async_client.warehouses.with_raw_response.retrieve(
                warehouse_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.update(
            warehouse_key="warehouse_key",
            warehouse={},
        )
        assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.update(
            warehouse_key="warehouse_key",
            warehouse={
                "connection_settings": {
                    "cluster_identifier": "analytics",
                    "database": "ANALYTICS",
                    "host": "acme.snowflakecomputing.com",
                    "iam_role_arn": "arn:aws:iam::123456789012:role/knock",
                    "port": 5439,
                    "region": "us-east-2",
                    "ssh_public_key": "ssh_public_key",
                    "ssh_tunnel_host": "ssh_tunnel_host",
                    "ssh_tunnel_port": 0,
                    "ssh_tunnel_username": "ssh_tunnel_username",
                    "username": "KNOCK",
                },
                "name": "Analytics",
                "type": "snowflake",
            },
            environment="development",
        )
        assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.warehouses.with_raw_response.update(
            warehouse_key="warehouse_key",
            warehouse={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = await response.parse()
        assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.warehouses.with_streaming_response.update(
            warehouse_key="warehouse_key",
            warehouse={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = await response.parse()
            assert_matches_type(WarehouseUpdateResponse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            await async_client.warehouses.with_raw_response.update(
                warehouse_key="",
                warehouse={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.list()
        assert_matches_type(AsyncEntriesCursor[Warehouse], warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.list(
            after="after",
            before="before",
            environment="development",
            limit=0,
        )
        assert_matches_type(AsyncEntriesCursor[Warehouse], warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.warehouses.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = await response.parse()
        assert_matches_type(AsyncEntriesCursor[Warehouse], warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.warehouses.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = await response.parse()
            assert_matches_type(AsyncEntriesCursor[Warehouse], warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.delete(
            warehouse_key="warehouse_key",
        )
        assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.delete(
            warehouse_key="warehouse_key",
            environment="development",
        )
        assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.warehouses.with_raw_response.delete(
            warehouse_key="warehouse_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = await response.parse()
        assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.warehouses.with_streaming_response.delete(
            warehouse_key="warehouse_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = await response.parse()
            assert_matches_type(WarehouseDeleteResponse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            await async_client.warehouses.with_raw_response.delete(
                warehouse_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_test(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.test(
            warehouse_key="warehouse_key",
        )
        assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_test_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        warehouse = await async_client.warehouses.test(
            warehouse_key="warehouse_key",
            environment="development",
        )
        assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_test(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.warehouses.with_raw_response.test(
            warehouse_key="warehouse_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        warehouse = await response.parse()
        assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_test(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.warehouses.with_streaming_response.test(
            warehouse_key="warehouse_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            warehouse = await response.parse()
            assert_matches_type(WarehouseTestResponse, warehouse, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_test(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `warehouse_key` but received ''"):
            await async_client.warehouses.with_raw_response.test(
                warehouse_key="",
            )

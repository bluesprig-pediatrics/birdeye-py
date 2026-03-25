"""GMB Products API resource (8 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.gmb_products import (
    CreateProductRequest,
    DeleteProductsRequest,
    ListProductsRequest,
    ProductLocationRequest,
    UpdateProductRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class GmbProductsResource(SyncResource):
    """Synchronous GMB Products operations."""

    def onboard_merchant(self, *, merchant_id: str | None = None) -> Any:
        """Onboard a Google Merchant Center account."""
        params = {"merchantId": merchant_id} if merchant_id else None
        return self._post("/v1/listing/public/product/setup/googleMerchant", params=params)

    def create_product(self, *, data: CreateProductRequest) -> Any:
        """Create a new Google product listing."""
        return self._post(
            "/v1/listing/public/product",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_product(self, *, product_id: str, data: UpdateProductRequest) -> Any:
        """Update an existing Google product listing."""
        return self._put(
            f"/v1/listing/public/product/{product_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_product(self, *, product_identifier: str) -> Any:
        """Get a Google product listing by identifier."""
        return self._get(f"/v1/listing/public/product/{product_identifier}")

    def delete_products(self, *, data: DeleteProductsRequest) -> Any:
        """Delete one or more Google product listings."""
        return self._post(
            "/v1/listing/public/product/deleteProduct",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def list_products(
        self,
        *,
        data: ListProductsRequest,
        page_size: int | None = None,
        page_number: int | None = None,
    ) -> Any:
        """List Google product listings with optional filtering."""
        params: dict[str, Any] = {}
        if page_size is not None:
            params["pageSize"] = page_size
        if page_number is not None:
            params["pageNumber"] = page_number
        return self._post(
            "/v1/listing/public/product/getList",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def add_to_location(self, *, data: ProductLocationRequest) -> Any:
        """Add Google products to a business location."""
        return self._post(
            "/v1/listing/public/product/addProduct",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def remove_from_location(self, *, data: ProductLocationRequest) -> Any:
        """Remove Google products from a business location."""
        return self._post(
            "/v1/listing/public/product/removeProduct",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncGmbProductsResource(AsyncResource):
    """Asynchronous GMB Products operations."""

    async def onboard_merchant(self, *, merchant_id: str | None = None) -> Any:
        """Onboard a Google Merchant Center account."""
        params = {"merchantId": merchant_id} if merchant_id else None
        return await self._post("/v1/listing/public/product/setup/googleMerchant", params=params)

    async def create_product(self, *, data: CreateProductRequest) -> Any:
        """Create a new Google product listing."""
        return await self._post(
            "/v1/listing/public/product",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_product(self, *, product_id: str, data: UpdateProductRequest) -> Any:
        """Update an existing Google product listing."""
        return await self._put(
            f"/v1/listing/public/product/{product_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_product(self, *, product_identifier: str) -> Any:
        """Get a Google product listing by identifier."""
        return await self._get(f"/v1/listing/public/product/{product_identifier}")

    async def delete_products(self, *, data: DeleteProductsRequest) -> Any:
        """Delete one or more Google product listings."""
        return await self._post(
            "/v1/listing/public/product/deleteProduct",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def list_products(
        self,
        *,
        data: ListProductsRequest,
        page_size: int | None = None,
        page_number: int | None = None,
    ) -> Any:
        """List Google product listings with optional filtering."""
        params: dict[str, Any] = {}
        if page_size is not None:
            params["pageSize"] = page_size
        if page_number is not None:
            params["pageNumber"] = page_number
        return await self._post(
            "/v1/listing/public/product/getList",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def add_to_location(self, *, data: ProductLocationRequest) -> Any:
        """Add Google products to a business location."""
        return await self._post(
            "/v1/listing/public/product/addProduct",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def remove_from_location(self, *, data: ProductLocationRequest) -> Any:
        """Remove Google products from a business location."""
        return await self._post(
            "/v1/listing/public/product/removeProduct",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

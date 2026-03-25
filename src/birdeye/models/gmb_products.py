"""Models for GMB Products API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class ProductPrice(BirdEyeModel):
    """Price model for a product."""

    amount: str | None = None
    currency_code: str | None = None


class CreateProductRequest(BirdEyeModel):
    """Request body for creating a product listing."""

    business_numbers: list[int] | None = None
    title: str | None = None
    description: str | None = None
    image_link: str | None = None
    additional_image_links: list[str] | None = None
    brand_name: str | None = None
    google_product_category_id: str | None = None
    price: ProductPrice | None = None
    sale_price: ProductPrice | None = None
    product_sku: str | None = None
    product_types: list[str] | None = None
    product_url: str | None = None
    status: str | None = None


class UpdateProductRequest(BirdEyeModel):
    """Request body for updating a product listing."""

    business_numbers: list[int] | None = None
    title: str | None = None
    description: str | None = None
    image_link: str | None = None
    additional_image_links: list[str] | None = None
    brand_name: str | None = None
    google_product_category_id: str | None = None
    price: ProductPrice | None = None
    sale_price: ProductPrice | None = None
    product_types: list[str] | None = None
    product_url: str | None = None
    status: str | None = None


class DeleteProductsRequest(BirdEyeModel):
    """Request body for deleting product listings."""

    product_ids: list[str] | None = None


class ListProductsRequest(BirdEyeModel):
    """Request body for listing products."""

    search: str | None = None
    status: list[str] | None = None
    business_numbers: list[int] | None = None


class ProductLocationRequest(BirdEyeModel):
    """Request body for add/remove products from location."""

    product_ids: list[str] | None = None

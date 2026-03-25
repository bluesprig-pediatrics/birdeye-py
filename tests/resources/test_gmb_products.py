import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.gmb_products import (
    CreateProductRequest,
    DeleteProductsRequest,
    ListProductsRequest,
    ProductLocationRequest,
    UpdateProductRequest,
)
from birdeye.resources.gmb_products import AsyncGmbProductsResource, GmbProductsResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestGmbProductsResourceSync:
    @respx.mock
    def test_create_product(self):
        respx.post(f"{BASE_URL}/v1/listing/public/product").respond(200, json={"productId": "prod-1"})
        resource = GmbProductsResource(_sync_transport())
        data = CreateProductRequest(title="Test Product", status="PUBLISH")
        result = resource.create_product(data=data)
        assert result is not None

    @respx.mock
    def test_get_product(self):
        respx.get(f"{BASE_URL}/v1/listing/public/product/prod-1").respond(200, json={"productId": "prod-1"})
        resource = GmbProductsResource(_sync_transport())
        result = resource.get_product(product_identifier="prod-1")
        assert result is not None

    @respx.mock
    def test_list_products(self):
        respx.post(f"{BASE_URL}/v1/listing/public/product/getList").respond(200, json={"products": []})
        resource = GmbProductsResource(_sync_transport())
        data = ListProductsRequest(search="Test", status=["PUBLISH"])
        result = resource.list_products(data=data, page_size=25, page_number=1)
        assert result is not None

    @respx.mock
    def test_delete_products(self):
        respx.post(f"{BASE_URL}/v1/listing/public/product/deleteProduct").respond(200, json={"deleted": 1})
        resource = GmbProductsResource(_sync_transport())
        data = DeleteProductsRequest(product_ids=["prod-1"])
        result = resource.delete_products(data=data)
        assert result is not None

    @respx.mock
    def test_add_to_location(self):
        respx.post(f"{BASE_URL}/v1/listing/public/product/addProduct").respond(200, json={"status": "ok"})
        resource = GmbProductsResource(_sync_transport())
        data = ProductLocationRequest(product_ids=["prod-1"])
        result = resource.add_to_location(data=data)
        assert result is not None


class TestGmbProductsResourceAsync:
    @respx.mock
    async def test_create_product(self):
        respx.post(f"{BASE_URL}/v1/listing/public/product").respond(200, json={"productId": "prod-2"})
        resource = AsyncGmbProductsResource(_async_transport())
        data = CreateProductRequest(title="Async Product")
        result = await resource.create_product(data=data)
        assert result is not None

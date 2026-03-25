from birdeye.models.gmb_products import (
    CreateProductRequest,
    DeleteProductsRequest,
    ListProductsRequest,
    ProductLocationRequest,
    ProductPrice,
    UpdateProductRequest,
)


def test_create_product_request():
    req = CreateProductRequest(
        business_numbers=[145308764185002],
        title="Dental Implant",
        brand_name="SmileCare",
        google_product_category_id="123",
        price=ProductPrice(amount="1500.00", currency_code="USD"),
        status="PUBLISH",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["title"] == "Dental Implant"
    assert data["brandName"] == "SmileCare"
    assert data["googleProductCategoryId"] == "123"


def test_product_price_camel():
    price = ProductPrice(amount="100.00", currency_code="USD")
    data = price.model_dump(by_alias=True, exclude_none=True)
    assert "currencyCode" in data
    assert "currency_code" not in data


def test_delete_products_request():
    req = DeleteProductsRequest(product_ids=["prod-1", "prod-2"])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "productIds" in data
    assert len(data["productIds"]) == 2


def test_list_products_request():
    req = ListProductsRequest(search="Dental", status=["PUBLISH", "DRAFT"], business_numbers=[123])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["search"] == "Dental"
    assert "businessNumbers" in data

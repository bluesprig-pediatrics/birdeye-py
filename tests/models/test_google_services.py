from birdeye.models.google_services import (
    CreateServiceRequest,
    DeleteServicesRequest,
    GetServicesRequest,
    UpdateServiceRequest,
)


def test_create_service_request():
    req = CreateServiceRequest(
        name="Customer Service",
        currency_code="USD",
        price=100.5,
        description="24x7 support",
        group="Hair Care",
        duration=90,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["name"] == "Customer Service"
    assert data["currencyCode"] == "USD"


def test_update_service_request_camel():
    req = UpdateServiceRequest(service_id="SERV001", name="Updated Service", currency_code="EUR")
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "serviceId" in data
    assert "service_id" not in data
    assert data["serviceId"] == "SERV001"


def test_delete_services_request():
    req = DeleteServicesRequest(service_ids=["SERV001", "SERV002"])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "serviceIds" in data
    assert len(data["serviceIds"]) == 2

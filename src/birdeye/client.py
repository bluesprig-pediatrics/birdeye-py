"""BirdEye sync and async client entry points."""

from __future__ import annotations

import sys

if sys.version_info >= (3, 11):
    from typing import Self
else:
    from typing_extensions import Self

from birdeye._base_client import DEFAULT_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT
from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.resources.aggregation import AggregationResource, AsyncAggregationResource
from birdeye.resources.business import AsyncBusinessResource, BusinessResource
from birdeye.resources.campaign import AsyncCampaignResource, CampaignResource
from birdeye.resources.competitor import AsyncCompetitorResource, CompetitorResource
from birdeye.resources.competitor_ai import (
    AsyncCompetitorAIResource,
    CompetitorAIResource,
)
from birdeye.resources.contact import AsyncContactResource, ContactResource
from birdeye.resources.contact_v2 import AsyncContactV2Resource, ContactV2Resource
from birdeye.resources.conversation import (
    AsyncConversationResource,
    ConversationResource,
)
from birdeye.resources.custom_fields import (
    AsyncCustomFieldsResource,
    CustomFieldsResource,
)
from birdeye.resources.employee import AsyncEmployeeResource, EmployeeResource
from birdeye.resources.faq import AsyncFAQResource, FAQResource
from birdeye.resources.gmb_products import AsyncGmbProductsResource, GmbProductsResource
from birdeye.resources.google_qna import AsyncGoogleQnAResource, GoogleQnAResource
from birdeye.resources.google_services import (
    AsyncGoogleServicesResource,
    GoogleServicesResource,
)
from birdeye.resources.insight_ai import AsyncInsightAIResource, InsightAIResource
from birdeye.resources.integration import AsyncIntegrationResource, IntegrationResource
from birdeye.resources.listing import AsyncListingResource, ListingResource
from birdeye.resources.media import AsyncMediaResource, MediaResource
from birdeye.resources.report import AsyncReportResource, ReportResource
from birdeye.resources.reviews import AsyncReviewsResource, ReviewsResource
from birdeye.resources.social import AsyncSocialResource, SocialResource
from birdeye.resources.subscription import (
    AsyncSubscriptionResource,
    SubscriptionResource,
)
from birdeye.resources.survey import AsyncSurveyResource, SurveyResource
from birdeye.resources.ticketing import AsyncTicketingResource, TicketingResource
from birdeye.resources.user import AsyncUserResource, UserResource
from birdeye.resources.webhook import AsyncWebhookResource, WebhookResource


class BirdEye:
    """Synchronous BirdEye API client."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        self._transport = SyncTransport(
            api_key=api_key, base_url=base_url, timeout=timeout, max_retries=max_retries, default_headers=default_headers
        )
        self.business = BusinessResource(self._transport)
        self.custom_fields = CustomFieldsResource(self._transport)
        self.user = UserResource(self._transport)
        self.reviews = ReviewsResource(self._transport)
        self.contact = ContactResource(self._transport)
        self.contact_v2 = ContactV2Resource(self._transport)
        self.campaign = CampaignResource(self._transport)
        self.aggregation = AggregationResource(self._transport)
        self.report = ReportResource(self._transport)
        self.survey = SurveyResource(self._transport)
        self.media = MediaResource(self._transport)
        self.social = SocialResource(self._transport)
        self.employee = EmployeeResource(self._transport)
        self.conversation = ConversationResource(self._transport)
        self.subscription = SubscriptionResource(self._transport)
        self.webhook = WebhookResource(self._transport)
        self.competitor = CompetitorResource(self._transport)
        self.competitor_ai = CompetitorAIResource(self._transport)
        self.insight_ai = InsightAIResource(self._transport)
        self.google_qna = GoogleQnAResource(self._transport)
        self.google_services = GoogleServicesResource(self._transport)
        self.faq = FAQResource(self._transport)
        self.listing = ListingResource(self._transport)
        self.gmb_products = GmbProductsResource(self._transport)
        self.ticketing = TicketingResource(self._transport)
        self.integration = IntegrationResource(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncBirdEye:
    """Asynchronous BirdEye API client."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        self._transport = AsyncTransport(
            api_key=api_key, base_url=base_url, timeout=timeout, max_retries=max_retries, default_headers=default_headers
        )
        self.business = AsyncBusinessResource(self._transport)
        self.custom_fields = AsyncCustomFieldsResource(self._transport)
        self.user = AsyncUserResource(self._transport)
        self.reviews = AsyncReviewsResource(self._transport)
        self.contact = AsyncContactResource(self._transport)
        self.contact_v2 = AsyncContactV2Resource(self._transport)
        self.campaign = AsyncCampaignResource(self._transport)
        self.aggregation = AsyncAggregationResource(self._transport)
        self.report = AsyncReportResource(self._transport)
        self.survey = AsyncSurveyResource(self._transport)
        self.media = AsyncMediaResource(self._transport)
        self.social = AsyncSocialResource(self._transport)
        self.employee = AsyncEmployeeResource(self._transport)
        self.conversation = AsyncConversationResource(self._transport)
        self.subscription = AsyncSubscriptionResource(self._transport)
        self.webhook = AsyncWebhookResource(self._transport)
        self.competitor = AsyncCompetitorResource(self._transport)
        self.competitor_ai = AsyncCompetitorAIResource(self._transport)
        self.insight_ai = AsyncInsightAIResource(self._transport)
        self.google_qna = AsyncGoogleQnAResource(self._transport)
        self.google_services = AsyncGoogleServicesResource(self._transport)
        self.faq = AsyncFAQResource(self._transport)
        self.listing = AsyncListingResource(self._transport)
        self.gmb_products = AsyncGmbProductsResource(self._transport)
        self.ticketing = AsyncTicketingResource(self._transport)
        self.integration = AsyncIntegrationResource(self._transport)

    async def close(self) -> None:
        await self._transport.close()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()

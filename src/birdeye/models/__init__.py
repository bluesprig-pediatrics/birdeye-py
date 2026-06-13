"""Pydantic models for BirdEye API requests and responses."""

from birdeye.models._base import BirdEyeModel
from birdeye.models.aggregation import AggregationSource, AddAggregationLinkRequest
from birdeye.models.business import (
    Address,
    Business,
    BusinessSearchResult,
    CreateBusinessRequest,
    UpdateBusinessRequest,
)
from birdeye.models.campaign import (
    CampaignRequestUrlRequest,
    DefaultReviewSourcesRequest,
)
from birdeye.models.competitor import (
    CompetitorInfo,
    CompetitorInsightRequest,
    CompetitorReviewRequest,
    CreateCompetitorEnterpriseRequest,
)
from birdeye.models.competitor_ai import (
    CompetitorAIReviewMetricsRequest,
    CompetitorAIReviewRequest,
)
from birdeye.models.contact import (
    Contact,
    SaveContactRequest,
    GetContactRequest,
    DeleteContactRequest,
    CheckinRequest,
    UpsertContactV2Request,
    CheckinV2Request,
)
from birdeye.models.conversation import Conversation, ListConversationsRequest
from birdeye.models.custom_fields import (
    CustomField,
    CreateCustomFieldRequest,
    UpdateCustomFieldRequest,
)
from birdeye.models.employee import Employee
from birdeye.models.gmb_products import CreateProductRequest, UpdateProductRequest
from birdeye.models.integration import AddBusinessIntegrationMappingRequest
from birdeye.models.listing import (
    ListingInsightsRequest,
    ListingDatapointsRequest,
    ListingKeywordsRequest,
)
from birdeye.models.media import Media, UploadMediaRequest
from birdeye.models.reviews import Review, ReviewsResult, ReviewReplyRequest
from birdeye.models.social import ScheduleSocialPostRequest
from birdeye.models.subscription import Subscription, CreateSubscriptionRequest
from birdeye.models.survey import Survey, CreateSurveyRequest
from birdeye.models.ticketing import CreateTicketRequest
from birdeye.models.user import User, CreateUserRequest, UpdateUserRequest
from birdeye.models.webhook import WebhookEvent, CreateWebhookSubscriptionRequest

__all__ = [
    "BirdEyeModel",
    # aggregation
    "AggregationSource",
    "AddAggregationLinkRequest",
    # business
    "Address",
    "Business",
    "BusinessSearchResult",
    "CreateBusinessRequest",
    "UpdateBusinessRequest",
    # campaign
    "CampaignRequestUrlRequest",
    "DefaultReviewSourcesRequest",
    # competitor
    "CompetitorInfo",
    "CompetitorInsightRequest",
    "CompetitorReviewRequest",
    "CreateCompetitorEnterpriseRequest",
    # competitor AI
    "CompetitorAIReviewMetricsRequest",
    "CompetitorAIReviewRequest",
    # contact
    "Contact",
    "SaveContactRequest",
    "GetContactRequest",
    "DeleteContactRequest",
    "CheckinRequest",
    "UpsertContactV2Request",
    "CheckinV2Request",
    # conversation
    "Conversation",
    "ListConversationsRequest",
    # custom fields
    "CustomField",
    "CreateCustomFieldRequest",
    "UpdateCustomFieldRequest",
    # employee
    "Employee",
    # GMB products
    "CreateProductRequest",
    "UpdateProductRequest",
    # integration
    "AddBusinessIntegrationMappingRequest",
    # listing
    "ListingInsightsRequest",
    "ListingDatapointsRequest",
    "ListingKeywordsRequest",
    # media
    "Media",
    "UploadMediaRequest",
    # reviews
    "Review",
    "ReviewsResult",
    "ReviewReplyRequest",
    # social
    "ScheduleSocialPostRequest",
    # subscription
    "Subscription",
    "CreateSubscriptionRequest",
    # survey
    "Survey",
    "CreateSurveyRequest",
    # ticketing
    "CreateTicketRequest",
    # user
    "User",
    "CreateUserRequest",
    "UpdateUserRequest",
    # webhook
    "WebhookEvent",
    "CreateWebhookSubscriptionRequest",
]

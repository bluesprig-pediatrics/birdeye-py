# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-03-25

### Added

- Synchronous client (`BirdEye`) and asynchronous client (`AsyncBirdEye`)
- Full coverage of all 26 BirdEye API categories (153 endpoints):
  - Business, Custom Fields, User, Reviews, Contact, Contact V2
  - Campaign, Aggregation, Report, Survey, Media, Social
  - Employee, Conversation, Subscription, Webhook
  - Competitor, Competitor AI, Insight AI
  - Google Q&A, Google Services, FAQ
  - Listing, GMB Products, Ticketing, Integration
- Typed Pydantic v2 models for all request and response objects
- Automatic camelCase/snake_case conversion
- Auto-pagination support with `PaginatedResponse` and `PageIterator`
- Retry with exponential backoff on 429 (rate limit) and 5xx errors
- Structured exception hierarchy: `BirdEyeError`, `APIError`, `AuthenticationError`, `RateLimitError`, `NotFoundError`, `ValidationError`
- Context manager support for both sync and async clients
- PEP 561 type stub marker (`py.typed`)
- 490 tests with 99% code coverage

"""
Demonstrates asynchronous usage of the BirdEye client.

Shows how to:
- Create an async client using an API key from the environment
- Retrieve a business by ID with await
- Search for businesses under a reseller account
- Fetch a reviews summary for a business
- Use the client as an async context manager

Run:
    BIRDEYE_API_KEY=your_key python examples/async_usage.py
"""

import asyncio
import os

from birdeye import AsyncBirdEye

API_KEY = os.environ["BIRDEYE_API_KEY"]
BUSINESS_ID = "123456789"
BUSINESS_NUMBER = "987654321"


async def main() -> None:
    async with AsyncBirdEye(api_key=API_KEY) as client:
        # Retrieve a single business by its ID
        business = await client.business.get(business_id=BUSINESS_ID)
        print(f"Business: {business.name} ({business.city}, {business.state})")

        # Search for sub-accounts under a reseller business number
        results = await client.business.search(
            business_number=BUSINESS_NUMBER,
            search_str="Coffee",
            page_size=10,
        )
        print(f"Search found {results.total_count} matching businesses")
        for biz in results.items:
            print(f"  - {biz.name} [{biz.business_id}]")

        # Fetch a reviews summary for the business
        summary = await client.reviews.get_summary(business_id=BUSINESS_ID)
        print(f"Reviews summary: {summary}")


if __name__ == "__main__":
    asyncio.run(main())

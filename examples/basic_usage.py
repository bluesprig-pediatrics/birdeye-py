"""
Demonstrates synchronous usage of the BirdEye client.

Shows how to:
- Create a client using an API key from the environment
- Retrieve a business by ID
- Search for businesses under a reseller account
- Fetch a reviews summary for a business

Run:
    BIRDEYE_API_KEY=your_key python examples/basic_usage.py
"""

import os

from birdeye import BirdEye

API_KEY = os.environ["BIRDEYE_API_KEY"]
BUSINESS_ID = "123456789"
BUSINESS_NUMBER = "987654321"


def main() -> None:
    with BirdEye(api_key=API_KEY) as client:
        # Retrieve a single business by its ID
        business = client.business.get(business_id=BUSINESS_ID)
        print(f"Business: {business.name} ({business.city}, {business.state})")

        # Search for sub-accounts under a reseller business number
        results = client.business.search(
            business_number=BUSINESS_NUMBER,
            search_str="Coffee",
            page_size=10,
        )
        print(f"Search found {results.total_count} matching businesses")
        for biz in results.items:
            print(f"  - {biz.name} [{biz.business_id}]")

        # Fetch a reviews summary for the business
        summary = client.reviews.get_summary(business_id=BUSINESS_ID)
        print(f"Reviews summary: {summary}")


if __name__ == "__main__":
    main()

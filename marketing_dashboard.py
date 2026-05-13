"""
Marketing Analytics Dashboard
Example data processing script for marketing campaign analysis.

Author: Federico Tapper
"""

import pandas as pd


def calculate_roas(revenue, spend):
    """
    Calculate Return On Ad Spend (ROAS).
    """
    if spend == 0:
        return 0

    return round(revenue / spend, 2)


def main():

    # Example marketing campaign data
    campaigns = [
        {
            "platform": "Facebook Ads",
            "spend": 1200,
            "revenue": 3500
        },
        {
            "platform": "Google Ads",
            "spend": 2000,
            "revenue": 5200
        },
        {
            "platform": "TikTok Ads",
            "spend": 800,
            "revenue": 1900
        }
    ]

    results = []

    for campaign in campaigns:

        roas = calculate_roas(
            campaign["revenue"],
            campaign["spend"]
        )

        results.append({
            "Platform": campaign["platform"],
            "Spend": campaign["spend"],
            "Revenue": campaign["revenue"],
            "ROAS": roas
        })

    df = pd.DataFrame(results)

    print("\nMarketing Campaign Performance\n")
    print(df)

    # Export CSV
    df.to_csv("campaign_performance.csv", index=False)

    print("\nCSV exported successfully.")


if __name__ == "__main__":
    main()
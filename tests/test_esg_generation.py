import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from services.esg_generation_service import generate_esg


sample_article = """
Microsoft announced a new sustainability initiative
to reduce carbon emissions across its global data centers.

The company plans to invest heavily in renewable energy
and improve energy efficiency over the next five years.
"""

result = generate_esg(sample_article)

print("\nHeadline:")
print(result["headline"])

print("\nSummary:")
print(result["summary"])

print("\nImpact:")
print(result["esg_impact"])
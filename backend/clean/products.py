"""In-memory product data used by the demo endpoints."""

from django.http import JsonResponse

# Demo catalog kept in memory; replace with models/DB when needed.
products = [
    {
        "id": 1,
        "name": "Sample Product",
        "price": 9.99,
        "description": "Starter item for the API demo",
        "rating": 4.5,
        "reviews": ["Works great", "Value for money"],
    },
    {
        "id": 2,
        "name": "Another Product",
        "price": 14.99,
        "description": "Second sample entry",
        "rating": 4.0,
        "reviews": ["Decent", "Would buy again"],
    },
]


def getProducts():
    # Helper kept for backward-compatibility; not used elsewhere right now.
    return JsonResponse(products, safe=False)

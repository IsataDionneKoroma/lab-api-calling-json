import json
from unittest.mock import Mock
from types import SimpleNamespace
from pydantic import ValidationError

from models import ProductListing
from validate_json import load_and_validate_json
from generate_listing import generate_product_listing


product = load_and_validate_json("data/valid_product.json")
assert product is not None

client = Mock()

listing_data = {
    "title": "Blue Cotton T-shirt",
    "description": "A comfortable blue cotton T-shirt for everyday wear. " * 20,
    "features": [
        "Cotton fabric",
        "Blue colour",
        "Casual style",
        "Everyday wear",
        "Simple design"
    ],
    "keywords": "cotton, shirt, blue, casual, clothing, fashion, basic, everyday, top, tshirt"
}


def mock_response(content, finish_reason="stop"):
    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=content),
                finish_reason=finish_reason
            )
        ]
    )


# Test 1: Valid API response
client.chat.completions.create.return_value = mock_response(
    json.dumps(listing_data)
)

listing = generate_product_listing(client, product)

assert isinstance(listing, ProductListing)
client.chat.completions.create.assert_called_once()

print("PASS: Valid API response accepted")


# Test 2: Invalid API response
invalid_listing = {**listing_data, "description": "Too short"}

client.chat.completions.create.return_value = mock_response(
    json.dumps(invalid_listing)
)

try:
    generate_product_listing(client, product)
except ValidationError:
    print("PASS: Invalid API response rejected")
else:
    raise AssertionError("Invalid response was accepted")


# Test 3: Unvalidated input
client.reset_mock()

try:
    generate_product_listing(client, product.model_dump())
except TypeError:
    client.chat.completions.create.assert_not_called()
    print("PASS: Unvalidated input blocked before API call")
else:
    raise AssertionError("Unvalidated input was accepted")


# Test 4: Empty API response
client.chat.completions.create.return_value = mock_response("")

try:
    generate_product_listing(client, product)
except ValueError:
    print("PASS: Empty API response rejected")
else:
    raise AssertionError("Empty response was accepted")
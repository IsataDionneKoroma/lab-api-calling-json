import json
from pathlib import Path
from unittest.mock import Mock, patch
from types import SimpleNamespace
from openai import OpenAIError

from client_handler import handle_client_request


payload = json.loads(
    Path("data/valid_product.json").read_text()
)

listing = json.loads(
    Path("outputs/live_listing.json").read_text()
)

client = Mock()


def mock_response(data):
    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content=json.dumps(data)
                ),
                finish_reason="stop"
            )
        ]
    )


# Test 1: Valid request
client.chat.completions.create.return_value = mock_response(listing)

success = handle_client_request(payload, client)

assert success["success"] is True
assert success["data"] is not None
assert success["errors"] == []

print("PASS: Valid client request")


# Test 2: Invalid request
invalid_payload = {**payload, "price": -19.99}

with patch("client_handler.create_client") as factory:
    invalid = handle_client_request(invalid_payload)
    factory.assert_not_called()

assert invalid["success"] is False
assert invalid["error_type"] == "input_validation"

print("PASS: Invalid request rejected before API call")


# Test 3: Invalid API output
bad_listing = {**listing, "description": "Too short"}

client.chat.completions.create.return_value = mock_response(bad_listing)

invalid_output = handle_client_request(payload, client)

assert invalid_output["success"] is False
assert invalid_output["error_type"] == "output_validation"

print("PASS: Invalid API output rejected")


# Test 4: API failure
client.chat.completions.create.side_effect = OpenAIError(
    "Simulated API failure"
)

api_failure = handle_client_request(payload, client)

assert api_failure["success"] is False
assert api_failure["error_type"] == "processing_error"

print("PASS: API failure handled")


# Verify consistent response structure
expected_keys = {"success", "data", "error_type", "errors"}

results = {
    "valid_request": success,
    "invalid_request": invalid,
    "invalid_output": invalid_output,
    "api_failure": api_failure
}

for result in results.values():
    assert set(result.keys()) == expected_keys

print("PASS: Consistent response structure")

Path("outputs/client_handler_results.json").write_text(
    json.dumps(results, indent=2),
    encoding="utf-8"
)

print("Client handler results saved")
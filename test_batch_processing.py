import json
from pathlib import Path
from unittest.mock import Mock
from types import SimpleNamespace

from batch_processing import load_batch, process_batch


def mock_response(name):
    listing = {
        "title": name,
        "description": (
            f"The {name} is presented here as a synthetic listing test. "
            * 15
        ),
        "features": [
            "Test feature one",
            "Test feature two",
            "Test feature three",
            "Test feature four",
            "Test feature five"
        ],
        "keywords": "clothing, cotton, casual, fashion, style, shirt, everyday, outfit, basic, wear"
    }

    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content=json.dumps(listing)
                ),
                finish_reason="stop"
            )
        ]
    )


payloads = load_batch("data/batch_products.json")

client = Mock()

client.chat.completions.create.side_effect = [
    mock_response("Cotton T-shirt"),
    mock_response("Cotton Polo Shirt")
]

summary = process_batch(payloads, client)

assert summary["total"] == 4
assert summary["successful"] == 2
assert summary["failed"] == 2

assert [
    result["success"] for result in summary["results"]
] == [True, False, True, False]

assert client.chat.completions.create.call_count == 2

print("PASS: Batch processing completed")
print("Total requests:", summary["total"])
print("Successful:", summary["successful"])
print("Failed:", summary["failed"])
print("Simulated API calls:", client.chat.completions.create.call_count)

output_file = Path("outputs/batch_mock_results.json")
output_file.write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8"
)

print("Batch results saved:", output_file)

# Test recovery after an API failure

from openai import OpenAIError

print("\nTesting batch resilience:")

failure_client = Mock()

failure_client.chat.completions.create.side_effect = [
    OpenAIError("Simulated API failure"),
    mock_response("Cotton Polo Shirt")
]

failure_summary = process_batch(payloads, failure_client)

assert failure_summary["total"] == 4
assert failure_summary["successful"] == 1
assert failure_summary["failed"] == 3

assert [
    result["success"]
    for result in failure_summary["results"]
] == [False, False, True, False]

assert failure_summary["results"][0]["error_type"] == "processing_error"

assert failure_client.chat.completions.create.call_count == 2

print("PASS: API exception handled")
print("PASS: Batch continued after API failure")
print("Successful:", failure_summary["successful"])
print("Failed:", failure_summary["failed"])

Path("outputs/batch_failure_results.json").write_text(
    json.dumps(failure_summary, indent=2),
    encoding="utf-8"
)
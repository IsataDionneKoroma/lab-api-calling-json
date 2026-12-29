import json
from pathlib import Path

from client_handler import handle_client_request


def process_batch(payloads, client=None):
    if not isinstance(payloads, list):
        raise ValueError("Batch input must be a JSON array")

    results = []

    for index, payload in enumerate(payloads, start=1):
        result = handle_client_request(payload, client)
        result["request_id"] = index
        results.append(result)

    successful = sum(result["success"] for result in results)

    return {
        "total": len(results),
        "successful": successful,
        "failed": len(results) - successful,
        "results": results
    }


def load_batch(file_path):
    with Path(file_path).open("r", encoding="utf-8") as file:
        return json.load(file)
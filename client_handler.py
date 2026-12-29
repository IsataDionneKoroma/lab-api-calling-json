from pydantic import ValidationError
from openai import OpenAIError

from models import ProductRequest
from generate_listing import create_client, generate_product_listing


def format_errors(error):
    return [
        {
            "field": ".".join(str(item) for item in issue["loc"]),
            "message": issue["msg"]
        }
        for issue in error.errors()
    ]


def handle_client_request(payload: dict, client=None):
    try:
        product = ProductRequest.model_validate(payload)

    except ValidationError as error:
        return {
            "success": False,
            "data": None,
            "error_type": "input_validation",
            "errors": format_errors(error)
        }

    try:
        if client is None:
            with create_client() as api_client:
                listing = generate_product_listing(
                    api_client, product
                )
        else:
            listing = generate_product_listing(client, product)

    except ValidationError as error:
        return {
            "success": False,
            "data": None,
            "error_type": "output_validation",
            "errors": format_errors(error)
        }

    except (OpenAIError, RuntimeError, ValueError) as error:
        return {
            "success": False,
            "data": None,
            "error_type": "processing_error",
            "errors": [{"message": type(error).__name__}]
        }

    return {
        "success": True,
        "data": listing.model_dump(),
        "error_type": None,
        "errors": []
    }
import json
from pathlib import Path
from pydantic import ValidationError
from models import ProductRequest


def load_and_validate_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        product = ProductRequest.model_validate(data)

        return product

    except FileNotFoundError:
        print(f"File not found: {file_path}")

    except json.JSONDecodeError as error:
        print(f"Invalid JSON syntax: {error}")

    except ValidationError as error:
        print("Product validation failed:")

        for issue in error.errors():
            field = ".".join(str(item) for item in issue["loc"])
            print(f"- {field}: {issue['msg']}")

    except (OSError, UnicodeError) as error:
        print(f"Unable to read file: {error}")

    return None

if __name__ == "__main__":
    data_dir = Path(__file__).resolve().parent / "data"

    test_files = [
        "valid_product.json",
        "invalid_product.json",
        "malformed_product.json",
        "missing_product.json"
    ]

    for filename in test_files:
        print(f"\nTesting: {filename}")

        product = load_and_validate_json(data_dir / filename)

        if product is not None:
            print("Validation successful")
            print(product.model_dump_json(indent=2))
        else:
            print("Request rejected.")
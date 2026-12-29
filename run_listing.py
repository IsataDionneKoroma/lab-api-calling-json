import sys
from pathlib import Path
from openai import OpenAIError
from pydantic import ValidationError

from validate_json import load_and_validate_json
from generate_listing import create_client, generate_product_listing


def main(file_path):
    product = load_and_validate_json(file_path)

    if product is None:
        print("Request rejected before API call.")
        return 1

    print("Input validation successful.")
    print("Sending validated data to OpenAI...")

    try:
        with create_client() as client:
            listing = generate_product_listing(client, product)

    except ValidationError as error:
        print("API output failed validation:")

        for issue in error.errors():
            field = ".".join(str(item) for item in issue["loc"])
            print(f"- {field}: {issue['msg']}")

            if field == "description":
                value = issue.get("input")

                if isinstance(value, str):
                    print(f"  Actual word count: {len(value.split())}")

        return 1

    except OpenAIError as error:
        print(f"API request failed: {type(error).__name__}")
        return 1

    except (RuntimeError, ValueError) as error:
        print(f"Processing failed: {error}")
        return 1

    print("Output validation successful.")

    result = listing.model_dump_json(indent=2)
    print(result)

    output_dir = Path(__file__).resolve().parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "live_listing.json"
    output_file.write_text(result, encoding="utf-8")

    print(f"\nListing saved to: {output_file}")

    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python run_listing.py <json_file>")
        sys.exit(1)

    sys.exit(main(sys.argv[1]))
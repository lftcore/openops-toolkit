
"""
OpenOps Toolkit
Webhook Payload Inspector

A lightweight utility for inspecting JSON webhook payloads.
"""

import argparse
import json
import sys
from pathlib import Path


def inspect_payload(payload: str) -> dict:
    """Validate and inspect a JSON payload."""

    try:
        data = json.loads(payload)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error

    if isinstance(data, dict):
        content_type = "object"
        fields = list(data.keys())
    elif isinstance(data, list):
        content_type = "array"
        fields = []
    else:
        content_type = type(data).__name__
        fields = []

    return {
        "valid": True,
        "type": content_type,
        "field_count": len(fields),
        "fields": fields,
        "formatted": json.dumps(data, indent=4, ensure_ascii=False),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Inspect and validate JSON webhook payloads."
    )

    parser.add_argument(
        "file",
        help="Path to the JSON payload file."
    )

    args = parser.parse_args()
    file_path = Path(args.file)

    if not file_path.is_file():
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    try:
        payload = file_path.read_text(encoding="utf-8")
        result = inspect_payload(payload)

        print("WEBHOOK PAYLOAD INSPECTOR")
        print("=" * 30)
        print(f"Valid JSON: {result['valid']}")
        print(f"Content type: {result['type']}")
        print(f"Number of fields: {result['field_count']}")

        if result["fields"]:
            print("\nFields:")
            for field in result["fields"]:
                print(f"  - {field}")

        print("\nFormatted payload:")
        print(result["formatted"])

    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

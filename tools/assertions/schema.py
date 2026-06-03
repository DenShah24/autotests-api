import jsonschema
from typing import Any, Dict


def validate_json_schema(data: Dict[str, Any], schema: Dict[str, Any]) -> None:
    try:
        jsonschema.validate(instance=data, schema=schema)
    except jsonschema.ValidationError as exc:
        raise AssertionError(f"JSON schema validation failed: {exc.message}") from exc
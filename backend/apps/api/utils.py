from typing import Dict, Any, List


def extract_input_data(input_obj) -> Dict[str, Any]:
    return {k: v for k, v in input_obj.__dict__.items() if not k.startswith("_")}


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]):
    missing = [
        field for field in required_fields if field not in data or not data[field]
    ]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")


def sanitize_string(value: str) -> str:
    if not value:
        return ""
    return value.strip()


def build_error_response(errors: List[str]) -> Dict[str, Any]:
    return {"success": False, "errors": errors}


def build_success_response(data: Any = None) -> Dict[str, Any]:
    response = {"success": True, "errors": []}
    if data:
        response.update(data)
    return response

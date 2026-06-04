
from models.contracts import ValidationResult


def normalize(name: str):
    return (
        name.replace("/", "")
        .replace("_", "")
        .replace("-", "")
        .lower()
    )


def validate_schema(schema):
    errors = []

    # -----------------------------------
    # Build normalized DB table lookup
    # -----------------------------------

    normalized_db_tables = {}

    for table_name in schema.db_schema.keys():
        normalized_db_tables[normalize(table_name)] = table_name

    # -----------------------------------
    # API ↔ DB Validation
    # -----------------------------------

    for api in schema.api_schema:
        normalized_api = normalize(api.path)

        if normalized_api not in normalized_db_tables:
            errors.append(
                f"Cross-layer validation failed: API does not map to DB table: {api.path}"
            )
            continue

        actual_table = normalized_db_tables[normalized_api]

        db_fields = set(schema.db_schema[actual_table].keys())

        # Request validation

        for field in api.request_fields:
            if field not in db_fields:
                errors.append(
                    f"API request field '{field}' missing in DB table '{actual_table}'"
                )

        # Response validation

        for field in api.response_fields:
            if field not in db_fields:
                errors.append(
                    f"API response field '{field}' missing in DB table '{actual_table}'"
                )

    # -----------------------------------
    # UI ↔ DB Validation
    # -----------------------------------

    all_db_fields = set()

    for table in schema.db_schema.values():
        all_db_fields.update(table.keys())

    for ui in schema.ui_schema:
        if ui.binds_to not in all_db_fields:
            errors.append(
                f"UI field not mapped to DB/API: {ui.binds_to}"
            )

    # -----------------------------------
    # Auth Validation
    # -----------------------------------

    valid_roles = set()

    for rule in schema.auth_rules:
        valid_roles.add(rule.role)

    if "admin" not in valid_roles:
        errors.append(
            "Security validation failed: admin role missing"
        )

    # -----------------------------------
    # Final Result
    # -----------------------------------

    return ValidationResult(
        valid=len(errors) == 0,
        errors=errors,
        repaired=False
    )


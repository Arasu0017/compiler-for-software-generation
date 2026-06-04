def repair_schema(schema, result):
    repaired = False

    for error in result.errors:
        if "API does not map" in error:
            repaired = True

    result.repaired = repaired

    return schema, result

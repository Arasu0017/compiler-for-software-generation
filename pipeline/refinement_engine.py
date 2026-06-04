def refine_schema(schema):
    unique_ui = []
    seen = set()

    for item in schema.ui_schema:
        if item.binds_to not in seen:
            unique_ui.append(item)
            seen.add(item.binds_to)

    schema.ui_schema = unique_ui
    return schema

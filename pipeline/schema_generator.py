from models.contracts import GeneratedSchema, APIEndpoint, UIComponent, AuthRule

def generate_schema(architecture):
    db_schema = {}
    api_schema = []
    ui_schema = []

    for entity in architecture.entities:
        db_schema[entity.name] = {
            field.name: field.type for field in entity.fields
        }

        api_schema.append(
            APIEndpoint(
                path=f"/{entity.name.lower()}",
                method="POST",
                request_fields=[f.name for f in entity.fields],
                response_fields=[f.name for f in entity.fields],
            )
        )

        for field in entity.fields:
            ui_schema.append(
                UIComponent(component="input", binds_to=field.name)
            )

    auth_rules = [
        AuthRule(role="admin", permissions=["*"]),
        AuthRule(role="user", permissions=["read"]),
    ]

    return GeneratedSchema(
        db_schema=db_schema,
        api_schema=api_schema,
        ui_schema=ui_schema,
        auth_rules=auth_rules,
    )

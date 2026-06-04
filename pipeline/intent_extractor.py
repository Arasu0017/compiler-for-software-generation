
from models.contracts import IntentIR, Entity, EntityField


DOMAIN_KNOWLEDGE = {
    "crm": {
        "entities": [
            {
                "name": "Contact",
                "fields": [
                    ("id", "INTEGER"),
                    ("name", "TEXT"),
                    ("email", "TEXT"),
                    ("phone", "TEXT"),
                ]
            },
            {
                "name": "Lead",
                "fields": [
                    ("id", "INTEGER"),
                    ("status", "TEXT"),
                    ("source", "TEXT"),
                ]
            }
        ],
        "roles": ["admin", "sales_rep"]
    },

    "payments": {
        "entities": [
            {
                "name": "Payment",
                "fields": [
                    ("id", "INTEGER"),
                    ("amount", "REAL"),
                    ("status", "TEXT"),
                ]
            },
            {
                "name": "Subscription",
                "fields": [
                    ("id", "INTEGER"),
                    ("plan", "TEXT"),
                    ("active", "BOOLEAN"),
                ]
            }
        ],
        "roles": ["billing_manager"]
    },

    "analytics": {
        "entities": [
            {
                "name": "AnalyticsEvent",
                "fields": [
                    ("id", "INTEGER"),
                    ("event_type", "TEXT"),
                    ("timestamp", "TEXT"),
                ]
            }
        ],
        "roles": ["analyst"]
    },

    "auth": {
        "entities": [
            {
                "name": "User",
                "fields": [
                    ("id", "INTEGER"),
                    ("email", "TEXT"),
                    ("password_hash", "TEXT"),
                    ("role", "TEXT"),
                ]
            }
        ],
        "roles": ["admin", "user"]
    }
}


def build_entity(entity_data):
    return Entity(
        name=entity_data["name"],
        fields=[
            EntityField(
                name=field_name,
                type=field_type
            )
            for field_name, field_type in entity_data["fields"]
        ]
    )


def extract_intent(prompt: str) -> IntentIR:
    lowered = prompt.lower()

    assumptions = []

    entities = []

    detected_roles = set()

    matched_domains = []

    # -------------------------
    # Domain Detection
    # -------------------------

    if any(word in lowered for word in ["crm", "contact", "lead"]):
        matched_domains.append("crm")

    if any(word in lowered for word in ["payment", "billing", "subscription", "premium"]):
        matched_domains.append("payments")

    if any(word in lowered for word in ["analytics", "dashboard", "metrics"]):
        matched_domains.append("analytics")

    if any(word in lowered for word in ["login", "auth", "role", "permission"]):
        matched_domains.append("auth")

    # -------------------------
    # Generate Entities
    # -------------------------

    for domain in matched_domains:
        knowledge = DOMAIN_KNOWLEDGE[domain]

        for entity_data in knowledge["entities"]:
            entities.append(build_entity(entity_data))

        for role in knowledge["roles"]:
            detected_roles.add(role)

    # -------------------------
    # Fallback Logic
    # -------------------------

    if not entities:
        assumptions.append(
            "No known business domain detected. Generated generic User entity."
        )

        entities.append(
            Entity(
                name="User",
                fields=[
                    EntityField(name="id", type="INTEGER"),
                    EntityField(name="email", type="TEXT"),
                ]
            )
        )

        detected_roles.update(["admin", "user"])

    # -------------------------
    # Remove Duplicates
    # -------------------------

    unique_entities = []

    seen = set()

    for entity in entities:
        if entity.name not in seen:
            unique_entities.append(entity)
            seen.add(entity.name)

    # -------------------------
    # Return IR
    # -------------------------

    return IntentIR(
        title="Generated System",
        description=prompt,
        entities=unique_entities,
        roles=list(detected_roles),
        assumptions_made=assumptions
    )

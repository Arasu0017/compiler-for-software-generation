
from models.contracts import (
    IntentIR,
    SystemArchitecture,
    Relationship
)


def infer_relationships(entity_names):
    relationships = []

    entity_set = set(entity_names)

    # -----------------------------------
    # CRM Relationships
    # -----------------------------------

    if "User" in entity_set and "Contact" in entity_set:
        relationships.append(
            Relationship(
                from_entity="Contact",
                to_entity="User",
                relationship_type="many-to-one"
            )
        )

    if "Lead" in entity_set and "Contact" in entity_set:
        relationships.append(
            Relationship(
                from_entity="Lead",
                to_entity="Contact",
                relationship_type="conversion"
            )
        )

    # -----------------------------------
    # Payment Relationships
    # -----------------------------------

    if "Subscription" in entity_set and "User" in entity_set:
        relationships.append(
            Relationship(
                from_entity="Subscription",
                to_entity="User",
                relationship_type="many-to-one"
            )
        )

    if "Payment" in entity_set and "Subscription" in entity_set:
        relationships.append(
            Relationship(
                from_entity="Payment",
                to_entity="Subscription",
                relationship_type="many-to-one"
            )
        )

    # -----------------------------------
    # Analytics Relationships
    # -----------------------------------

    if "AnalyticsEvent" in entity_set and "User" in entity_set:
        relationships.append(
            Relationship(
                from_entity="AnalyticsEvent",
                to_entity="User",
                relationship_type="many-to-one"
            )
        )

    return relationships


def generate_architecture(ir: IntentIR):

    relationships = infer_relationships(
        [e.name for e in ir.entities]
    )

    services = [
        "auth-service",
        "api-gateway",
        "database-service"
    ]

    flows = [
        "UI -> API Gateway -> Services -> Database"
    ]

    return SystemArchitecture(
        services=services,
        flows=flows,
        entities=ir.entities,
        relationships=relationships
    )

from pydantic import BaseModel
from typing import List, Dict

class EntityField(BaseModel):
    name: str
    type: str
    required: bool = True

class Entity(BaseModel):
    name: str
    fields: List[EntityField]

class APIEndpoint(BaseModel):
    path: str
    method: str
    request_fields: List[str]
    response_fields: List[str]

class UIComponent(BaseModel):
    component: str
    binds_to: str

class AuthRule(BaseModel):
    role: str
    permissions: List[str]

class IntentIR(BaseModel):
    title: str
    description: str
    entities: List[Entity]
    roles: List[str]
    assumptions_made: List[str] = []

class Relationship(BaseModel):
    from_entity: str
    to_entity: str
    relationship_type: str


class SystemArchitecture(BaseModel):
    services: List[str]
    flows: List[str]
    entities: List[Entity]
    relationships: List[Relationship]


class GeneratedSchema(BaseModel):
    db_schema: Dict
    api_schema: List[APIEndpoint]
    ui_schema: List[UIComponent]
    auth_rules: List[AuthRule]

class ValidationResult(BaseModel):
    valid: bool
    errors: List[str]
    repaired: bool = False

class RuntimeExecutionResult(BaseModel):
    success: bool
    logs: List[str]

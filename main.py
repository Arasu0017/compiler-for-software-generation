from pipeline.deterministic import set_deterministic_seed
from pipeline.intent_extractor import extract_intent
from pipeline.architecture_generator import generate_architecture
from pipeline.schema_generator import generate_schema
from pipeline.validation_engine import validate_schema
from pipeline.repair_engine import repair_schema
from pipeline.runtime_executor import execute_runtime
from pipeline.refinement_engine import refine_schema

def compile_system(prompt: str):
    set_deterministic_seed()

    ir = extract_intent(prompt)
    architecture = generate_architecture(ir)
    schema = generate_schema(architecture)

    schema = refine_schema(schema)

    validation = validate_schema(schema)

    if not validation.valid:
        schema, validation = repair_schema(schema, validation)

    runtime = execute_runtime(schema)

    return {
        "intent_ir": ir.model_dump(),
        "architecture": architecture.model_dump(),
        "schema": schema.model_dump(),
        "validation": validation.model_dump(),
        "runtime": runtime.model_dump(),
    }

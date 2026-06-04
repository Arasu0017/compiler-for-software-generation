import time

from pipeline.intent_extractor import extract_intent
from pipeline.architecture_generator import generate_architecture
from pipeline.schema_generator import generate_schema
from pipeline.validation_engine import validate_schema
from pipeline.repair_engine import repair_schema
from pipeline.runtime_executor import execute_runtime

TEST_DATASET = [
    "Build a food delivery platform",
    "Create a banking dashboard",
    "Ticket booking system",
    "Ride sharing app",
    "Social media platform",
]

def run_benchmarks():
    results = []

    for prompt in TEST_DATASET:
        start = time.perf_counter()
        retries = 0

        try:
            ir = extract_intent(prompt)
            architecture = generate_architecture(ir)
            schema = generate_schema(architecture)

            validation = validate_schema(schema)

            if not validation.valid:
                schema, validation = repair_schema(schema, validation)
                retries += 1

            runtime = execute_runtime(schema)

            results.append({
                "prompt": prompt,
                "success": runtime.success,
                "latency": round(time.perf_counter() - start, 2),
                "retries": retries,
                "validation_failures": validation.errors,
            })

        except Exception as e:
            results.append({
                "prompt": prompt,
                "success": False,
                "latency": 0,
                "retries": retries,
                "validation_failures": [str(e)],
            })

    return results

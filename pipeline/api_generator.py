from fastapi import FastAPI

def generate_fastapi_runtime():
    app = FastAPI()

    @app.get("/")
    def root():
        return {"status": "compiler-runtime-active"}

    return app

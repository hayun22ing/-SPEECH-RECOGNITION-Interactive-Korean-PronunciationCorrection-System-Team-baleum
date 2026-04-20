from fastapi import FastAPI

from app.routers.analyze import router as analyze_router


app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(analyze_router)

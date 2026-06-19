import uvicorn
from fastapi import FastAPI

app = FastAPI(title="Poetry Hands-on Test")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Poetry está funcionando!"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/soma/{a}/{b}")
def soma(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

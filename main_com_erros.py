import os
from fastapi import FastAPI
import uvicorn
import sys

app = FastAPI(title="Poetry Hands-on Test")


@app.get("/")
def read_root():
    return {"message": "Poetry está funcionando!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/soma")
def soma(a, b):
    return a + b


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
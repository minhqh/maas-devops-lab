from fastapi import FastAPI, HTTPException
import socket
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="MaaS DevOps Lab")

Instrumentator().instrument(app).expose(app)

def fibonacci(n: int) -> int:
    """Thuật toán đệ quy tính Fibonacci có độ phức tạp cao nhằm tốn CPU"""
    if n < 0:
        raise ValueError("n must not be non-negative")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

@app.get("/")
def root():
    container_id = socket.gethostname()
    return {"message": "Welcome to MaaS API", "container_id": container_id}

@app.get("/fibonacci/{n}")
def get_fibonacci(n: int):
    if n > 45:
        raise HTTPException(status_code=400, detail="Number too large, server might crash!")
    
    result = fibonacci(n)

    container_id = socket.gethostname()

    return {
        "n": n,
        "result": result,
        "processed_by": container_id
    }
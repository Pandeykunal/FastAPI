from fastapi import FastAPI, Request
import time

app = FastAPI()


# Middleware
@app.middleware("http")
async def timing_middleware(request: Request, call_next):

    # Code executed BEFORE the endpoint
    start_time = time.time()

    print(f"Incoming request: {request.method} {request.url}")

    # Pass request to the endpoint
    response = await call_next(request)

    # Code executed AFTER the endpoint
    process_time = time.time() - start_time

    print(f"Request completed in {process_time:.4f} seconds")

    # Add custom response header
    response.headers["X-Process-Time"] = str(process_time)

    return response


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/students")
def get_students():
    return [
        {"id": 1, "name": "Kunal"},
        {"id": 2, "name": "Rahul"}
    ]

import time
import uuid
from fastapi import FastAPI, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI()

# 1. Strict CORS Setup
# Only your assigned origin is allowed. Do NOT use ["*"]
ALLOWED_ORIGIN = "https://dash-eq5kgl.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Required Middleware for Custom Headers (Request ID & Process Time)
@app.middleware("http")
async def add_custom_headers(request: Request, call_next):
    start_time = time.time()
    
    # Generate a unique UUID for X-Request-ID
    request_id = str(uuid.uuid4())
    
    # Process the request and get the response
    response = await call_next(request)
    
    # Calculate process time in seconds
    process_time = time.time() - start_time
    
    # Inject the required headers into every response
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = f"{process_time:.6f}"
    
    return response

# 3. The Metrics Endpoint
@app.get("/stats")
async def get_stats(values: str = Query(..., description="Comma-separated integers")):
    # Convert the comma-separated string into a list of integers
    try:
        int_list = [int(x.strip()) for x in values.split(",") if x.strip()]
    except ValueError:
        return JSONResponse(status_code=400, content={"error": "Invalid integers provided"})

    if not int_list:
        return JSONResponse(status_code=400, content={"error": "No values provided"})

    # Compute descriptive statistics
    count = len(int_list)
    total_sum = sum(int_list)
    minimum = min(int_list)
    maximum = max(int_list)
    mean = round(total_sum / count, 2)  # Rounded to 2 decimal places to fit ±0.01 requirement

    # Return the exact JSON structure required
    return {
        "email": "22f2001106@ds.study.iitm.ac.in",  # Replace with your actual email
        "count": count,
        "sum": total_sum,
        "min": minimum,
        "max": maximum,
        "mean": mean
    }


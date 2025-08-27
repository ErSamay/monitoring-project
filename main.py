import asyncio
from fastapi import FastAPI, HTTPException
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import time
import random
import logging
import json
from datetime import datetime
import uvicorn

# Debug: Print to verify asyncio is imported
print("DEBUG: asyncio imported successfully:", asyncio)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(title="Demo Service", description="A simple service for monitoring demo")

# Prometheus metrics
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status_code'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration in seconds', ['method', 'endpoint'])

# Middleware to track metrics
@app.middleware("http")
async def track_requests(request, call_next):
    start_time = time.time()
    
    # Generate a trace ID for this request
    trace_id = f"trace-{int(time.time() * 1000000)}-{random.randint(1000, 9999)}"
    
    # Log request start
    logger.info(f"[{trace_id}] Request started: {request.method} {request.url.path}")
    
    response = await call_next(request)
    
    # Calculate duration
    duration = time.time() - start_time
    
    # Update metrics
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path,
        status_code=response.status_code
    ).inc()
    
    REQUEST_DURATION.labels(
        method=request.method,
        endpoint=request.url.path
    ).observe(duration)
    
    # Log request completion
    logger.info(f"[{trace_id}] Request completed: {request.method} {request.url.path} - Status: {response.status_code} - Duration: {duration:.3f}s")
    
    return response

@app.get("/")
async def root():
    """Simple hello world endpoint"""
    logger.info("Hello world endpoint called")
    return {"message": "Hello World!", "timestamp": datetime.now().isoformat()}

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    """Get user by ID - simulates database lookup"""
    # Debug: Log that we're about to use asyncio
    logger.info(f"DEBUG: About to use asyncio.sleep, asyncio module is: {asyncio}")
    
    # Simulate some processing time
    processing_time = random.uniform(0.1, 0.5)
    await asyncio.sleep(processing_time)
    
    # Simulate occasional errors
    if random.random() < 0.1:  # 10% error rate
        logger.error(f"User {user_id} not found in database")
        raise HTTPException(status_code=404, detail="User not found")
    
    logger.info(f"User {user_id} retrieved successfully")
    return {
        "user_id": user_id,
        "username": f"user_{user_id}",
        "email": f"user_{user_id}@example.com",
        "processing_time": processing_time
    }

@app.get("/slow")
async def slow_endpoint():
    """Endpoint that simulates slow processing"""
    processing_time = random.uniform(1.0, 3.0)
    logger.info(f"Slow endpoint called - will take {processing_time:.2f} seconds")
    
    # Simulate work
    await asyncio.sleep(processing_time)
    
    logger.info("Slow endpoint completed")
    return {"message": "This was slow!", "processing_time": processing_time}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint"""
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
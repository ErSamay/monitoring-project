#!/usr/bin/env python3
"""
Traffic generator script to simulate user activity
This will make requests to our FastAPI service to generate metrics and logs
"""

import requests
import time
import random
import threading
from concurrent.futures import ThreadPoolExecutor
import sys

# Base URL of our service
BASE_URL = "http://localhost:8000"

def make_request(endpoint, method="GET"):
    """Make a single request to the specified endpoint"""
    try:
        url = f"{BASE_URL}{endpoint}"
        response = requests.get(url, timeout=10)
        print(f"✅ {method} {endpoint} -> {response.status_code} ({response.elapsed.total_seconds():.3f}s)")
        return response.status_code
    except requests.exceptions.RequestException as e:
        print(f"❌ {method} {endpoint} -> Error: {e}")
        return 500

def generate_traffic():
    """Generate realistic traffic patterns"""
    endpoints = [
        "/",
        "/health",
        "/users/1",
        "/users/2",
        "/users/3",
        "/users/999",  # This might cause 404s
        "/slow",
    ]
    
    weights = [0.3, 0.2, 0.15, 0.15, 0.1, 0.05, 0.05]  # Probability of hitting each endpoint
    
    while True:
        # Choose endpoint based on weights
        endpoint = random.choices(endpoints, weights=weights)[0]
        
        # Make the request
        make_request(endpoint)
        
        # Random delay between requests (0.5 to 2 seconds)
        delay = random.uniform(0.5, 2.0)
        time.sleep(delay)

def burst_traffic():
    """Generate burst traffic every 30 seconds"""
    while True:
        time.sleep(30)  # Wait 30 seconds
        print("\n🚀 Generating burst traffic...")
        
        # Make 10 rapid requests
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = []
            for _ in range(10):
                endpoint = random.choice(["/", "/users/1", "/users/2"])
                futures.append(executor.submit(make_request, endpoint))
            
            # Wait for all to complete
            for future in futures:
                future.result()
        
        print("💥 Burst complete!\n")

def main():
    print("🚀 Starting traffic generator...")
    print(f"📡 Target: {BASE_URL}")
    print("⏹️  Press Ctrl+C to stop\n")
    
    # Test if service is running
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"✅ Service is running (Status: {response.status_code})\n")
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to service. Make sure it's running on http://localhost:8000")
        sys.exit(1)
    
    # Start background burst traffic generator
    burst_thread = threading.Thread(target=burst_traffic, daemon=True)
    burst_thread.start()
    
    try:
        # Generate continuous traffic
        generate_traffic()
    except KeyboardInterrupt:
        print("\n🛑 Stopping traffic generator...")
        print("📊 Check Grafana at http://localhost:3000 (admin/admin123)")

if __name__ == "__main__":
    main()
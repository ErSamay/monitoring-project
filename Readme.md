# FastAPI Observability Stack

A complete monitoring solution for Python web services using industry-standard tools. This project demonstrates how to implement **metrics**, **logs**, and **traces** - the three pillars of observability.

## 🎯 What This Project Does

- **FastAPI Service**: A web API with multiple endpoints for testing
- **Prometheus**: Collects and stores application metrics (request counts, response times, errors)
- **Grafana**: Beautiful dashboards to visualize metrics and logs in real-time
- **Loki**: Log aggregation system for centralized logging
- **Promtail**: Automatically collects logs from Docker containers

## 📋 Prerequisites

- Docker and Docker Compose installed
- Python 3.8+ (optional, for traffic generator)

## 🚀 How to Run

### Start the Complete Stack

```bash
# Build and start all services
docker-compose up --build

# Or run in background
docker-compose up --build -d
```

### Access the Services

Once running, you can access:

- **FastAPI Application**: http://localhost:8000
- **Grafana Dashboard**: http://localhost:3000 (login: admin/admin123)
- **Prometheus Metrics**: http://localhost:9090

### Generate Test Traffic

```bash
# Install Python requests library (if not already installed)
pip install requests

# Run the traffic generator to see metrics in action
python traffic_generator.py
```

### View Monitoring Dashboard

1. Open Grafana at http://localhost:3000
2. Login with username: `admin`, password: `admin123`
3. Go to Dashboards → FastAPI Monitoring Dashboard
4. Watch real-time metrics and logs!

## 🔍 What You'll Monitor

### Real-time Metrics
- **Request Rate**: Requests per second
- **Response Times**: How fast your API responds (50th, 95th percentiles)
- **Error Rates**: Failed requests and error types
- **Total Request Count**: Running count of all requests

### Application Logs
- Structured JSON logs with trace IDs
- Real-time log streaming in Grafana
- Filterable by log level, endpoint, or trace ID
- Correlated with metrics for full observability

### Available API Endpoints
- `GET /` - Basic health check
- `GET /slow` - Simulates slow responses (2-5 seconds)
- `GET /error` - Randomly throws errors (20% chance)
- `GET /users/{user_id}` - User lookup with validation
- `GET /metrics` - Prometheus metrics endpoint

## 📊 Dashboard Features

The Grafana dashboard provides:

1. **Request Volume**: Live graph showing traffic patterns
2. **Response Time Trends**: Performance over time
3. **Error Rate Monitoring**: Track application health
4. **Log Explorer**: Search and filter application logs
5. **Alert Conditions**: Visual indicators when metrics exceed thresholds

## 🛠️ Troubleshooting

### Common Issues

**Port conflicts**: If ports are in use, stop the services:
```bash
docker-compose down
```

**Services not starting**: Check logs:
```bash
docker-compose logs [service-name]
```

**No metrics showing**: Verify Prometheus targets at http://localhost:9090/targets

**Fresh restart**: Remove all data and restart:
```bash
docker-compose down -v
docker-compose up --build
```

## 🎬 Demo Workflow

1. Start the stack: `docker-compose up --build`
2. Verify services are running by visiting each URL
3. Run traffic generator: `python traffic_generator.py`
4. Open Grafana dashboard to see live metrics
5. Explore logs, filter by trace IDs, and correlate with metrics

## 🌟 Key Benefits

- **Production-Ready**: Uses industry-standard tools
- **Auto-Configured**: Everything works out of the box
- **Scalable**: Easily extend to monitor multiple services
- **Educational**: Learn observability best practices
- **Docker-Based**: Consistent across all environments

## 📚 Technologies Used

- **FastAPI**: Modern Python web framework
- **Prometheus**: Metrics collection and storage
- **Grafana**: Data visualization and dashboards
- **Loki**: Log aggregation system
- **Promtail**: Log shipping agent
- **Docker Compose**: Multi-container orchestration

## 🔧 Useful Commands

```bash
# View service logs
docker-compose logs fastapi-app

# Restart specific service
docker-compose restart grafana

# Stop all services
docker-compose down

# Check running containers
docker-compose ps
```

This monitoring stack provides everything you need to observe and debug web applications in development and production environments!
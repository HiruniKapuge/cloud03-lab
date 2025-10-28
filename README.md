# Cloud03 Lab

A simple cloud application deployment lab demonstrating containerization and cloud-ready application development.

## Overview

This lab provides a basic Flask web application that can be containerized and deployed to cloud platforms. The application includes health check endpoints and environment information endpoints.

## Features

- Simple REST API with Flask
- Health check endpoint for container orchestration
- Environment information endpoint
- Docker containerization
- Docker Compose for local development
- Production-ready with Gunicorn

## Prerequisites

- Python 3.11+
- Docker
- Docker Compose (optional, for local development)

## Local Development

### Running with Python

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

The application will be available at http://localhost:5000

### Running with Docker Compose

```bash
docker-compose up
```

The application will be available at http://localhost:5000

## API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check endpoint
- `GET /info` - Application and environment information

## Building Docker Image

```bash
docker build -t cloud03-lab:latest .
```

## Running Docker Container

```bash
docker run -p 5000:5000 cloud03-lab:latest
```

## Environment Variables

- `PORT` - Port number (default: 5000)
- `ENVIRONMENT` - Environment name (default: development)

## Testing

Test the endpoints using curl:

```bash
# Home endpoint
curl http://localhost:5000/

# Health check
curl http://localhost:5000/health

# Info endpoint
curl http://localhost:5000/info
```

## Deployment

This application is ready to be deployed to various cloud platforms:
- AWS (ECS, Elastic Beanstalk, App Runner)
- Google Cloud Platform (Cloud Run, App Engine)
- Azure (Container Instances, App Service)
- Any Kubernetes cluster

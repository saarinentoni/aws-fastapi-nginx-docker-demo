# AWS EC2 Multi-Container Deployment (Docker + Nginx + FastAPI)

This project demonstrates a production-style web application deployed on AWS EC2 using Docker and Docker Compose.

The setup follows a common real-world backend architecture where:
- Nginx acts as a reverse proxy
- FastAPI runs as an internal backend service
- Docker Compose orchestrates multiple containers
- Only Nginx is publicly exposed to the internet

## Overview

The application consists of:
- FastAPI backend (Python)
- Nginx reverse proxy
- Docker Compose orchestration
- Amazon Linux 2023 (EC2)
- Public HTTP access via AWS Security Groups

The backend service is not directly exposed to the internet.
Nginx forwards incoming HTTP requests to the internal FastAPI container.

## Architecture

Internet
    ↓
AWS Security Group (Port 80 open)
    ↓
EC2 Instance (Amazon Linux 2023)
    ↓
Docker Network
    ↓
Nginx (Reverse Proxy, Port 80)
    ↓
FastAPI (Port 8000, internal only)

## Technologies Used

- Docker
- Docker Compose
- Nginx
- FastAPI
- AWS EC2
- Amazon Linux 2023
- Git & GitHub

## Endpoints

/ → Returns application message
/health → Health check endpoint

Example request:

GET /health

Example response:

{ "status": "ok" }

## Running Locally

### Requirements
- Docker (Docker Desktop recommended)
- Docker Compose (works with both `docker compose` and `docker-compose`)

### Start

git clone https://github.com/saarinentoni/aws-fastapi-nginx-docker-demo.git
cd aws-fastapi-nginx-docker-demo
docker compose up -d --build

If your system uses the legacy command:

docker-compose up -d --build


### Test

Open in browser:
http://localhost

Health check:
http://localhost/health

Or test with curl:
curl -i http://localhost/health


### Stop

docker compose down

Legacy:
docker-compose down


## What This Project Demonstrates

- Multi-container architecture
- Reverse proxy configuration
- Internal container networking
- Public cloud deployment (AWS EC2)
- Production-style backend setup
- Version control with GitHub

## Future Improvements

- HTTPS (Let's Encrypt)
- Custom domain (Route53)
- CI/CD pipeline (GitHub Actions)
- Container health checks
- Logging and monitoring

## Author

Toni Saarinen
https://github.com/saarinentoni




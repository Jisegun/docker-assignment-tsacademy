# Love Calculator

## Project Overview

Love Calculator is a simple Python Flask web application
that calculates a playful compatibility percentage between
two names.

The application uses Redis to store recent calculations.
Docker and Docker Compose are used to containerise and
deploy the application.

## Technologies Used

- Python 3.12
- Flask
- Redis
- Docker
- Docker Compose
- Git and GitHub
- Docker Hub

## Application Features

- Enter two names.
- Calculate a love compatibility percentage.
- Display the calculation result.
- Store recent calculation history in Redis.
- Retain history using Docker persistent volumes.

## Project Structure

love-calculator/
- app.py
- requirements.txt
- Dockerfile
- compose.yaml
- README.md
- screenshots/

## How to Build the Application

Build the Docker image:

docker compose build

## How to Run the Application

Start the services:

docker compose up -d

Access the application:

http://localhost:5000

## Docker Containers

Two services are defined:

1. Web: Runs the Flask application.
2. Redis: Stores calculation history.

## Docker Volume

The application uses a named Docker volume called
redis_data.

The volume is mounted at /data inside the Redis container.

Redis append-only persistence is enabled to preserve
stored calculation history.

The data remains available when containers are removed
and recreated, provided the volume is not deleted.

## Docker Networking

A bridge network called love-network is configured.

Both the Flask and Redis containers connect to this network.

The Flask application communicates with Redis through
the service hostname redis on port 6379.

## Docker Compose

Docker Compose manages the two application services.

Start:

docker compose up -d --build

Stop:

docker compose down

View containers:

docker compose ps

View logs:

docker compose logs

## Docker Hub Repository

Public Docker Hub Repository:

https://hub.docker.com/r/segdev12/love-calculator

## Screenshots

The screenshots folder contains evidence of:

- Docker images
- Docker Hub repository
- Docker volumes
- Docker network
- Docker Compose deployment

## Learning Outcomes

Through this assignment, I learned how to:

- Develop a Python web application.
- Create a Dockerfile.
- Build and manage Docker images.
- Configure Docker networking.
- Implement persistent storage with Docker volumes.
- Deploy multiple containers with Docker Compose.
- Publish a Docker image to Docker Hub.

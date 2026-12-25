# Cloud-Native Campus Library Status Microservice

This project demonstrates how to containerize a lightweight **Flask** web microservice using **Docker**, themed around a **Campus Library Status Microservice**.

## Project Files

- **`Dockerfile`**: Defines the container image based on `python:alpine3.7`, copies the application files into `/app`, installs dependencies from `requirements.txt`, exposes port `5000`, and runs `dockerize.py`.
- **`dockerize.py`**: A Flask web server running on `0.0.0.0:5000` that returns the library service status on the root route (`/`).
- **`requirements.txt`**: Lists the required Python package (`flask`).

## Prerequisites

- **Docker Desktop** installed and running on your machine.

## How to Build and Run

1. Open a terminal in the project folder and build the Docker image:
   ```bash
   docker build -t campus-library-status .
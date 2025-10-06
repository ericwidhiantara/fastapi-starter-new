# Fastapi Starter Project

This project is a FastAPI-based starter project.

## Prerequisites

- Python 3.9+
- Docker (for containerized deployment)
- MongoDB

## Getting Started

There are two ways to run this project:

### 1. Running with Docker (Recommended)

This is the easiest way to get the application running.

**Steps:**

1.  **Set up the database:**
    The project requires a MongoDB instance. You can run one locally using Docker:
    ```bash
    docker-compose -f docker-compose-mongo.yml up -d
    ```

2.  **Configure environment variables:**
    Create a `.env` file from the example:
    ```bash
    cp .env-example .env
    ```
    Then, edit the `.env` file with your specific configuration, such as your database connection string and JWT secret keys. For a local MongoDB instance, your `MONGODB_URL` will look like this:
    ```
    MONGODB_URL="mongodb://root:root@localhost:27017/"
    ```

3.  **Build and run the application:**
    A build script is provided to streamline the process:
    ```bash
    sh build.sh
    ```
    This script will build the Docker image and start the container. The API will be accessible at `http://localhost:8181`.

### 2. Running Locally

If you prefer to run the application without Docker, follow these steps:

**Steps:**

1.  **Set up the database:**
    Ensure you have a running MongoDB instance. You can use the same `docker-compose-mongo.yml` file as described in the Docker setup.

2.  **Install dependencies:**
    It is highly recommended to use a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
    Then, install the required packages:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure environment variables:**
    Create a `.env` file as described in the Docker setup and fill in the necessary values.

4.  **Run the application:**
    The `main.py` file is the entry point. Use `uvicorn` to run the app:
    ```bash
    uvicorn app.app:app --host 0.0.0.0 --port 8080 --reload
    ```
    The API will be accessible at `http://localhost:8080`.

## API Documentation

Once the application is running, you can access the interactive API documentation (Swagger UI) at `http://localhost:8181/docs` (for Docker) or `http://localhost:8080/docs` (for local setup).

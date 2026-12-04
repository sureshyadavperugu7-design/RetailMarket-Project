# RetailMarket Application

A Flask-based Retail Marketplace application with MySQL connectivity and Docker containerization.

## Technologies

- Python 3.12
- Flask
- MySQL
- Docker
- Pytest
- Azure Pipelines

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| / | Application information |
| /health | Application health check |
| /db-health | MySQL connectivity check |

## Run Locally

Install dependencies:

    python -m pip install -r services/product-service/requirements.txt

Start the application:

    cd services/product-service
    python app.py

## Run Tests

    python -m pytest -v tests/

Run the test command from the services/product-service directory.

## CI Pipeline

The azure-pipelines.yml file automates dependency installation, application testing, and Docker image building when code is pushed to the main branch.

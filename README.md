# E-Commerce Backend – Complete Documentation

## 1. Project Overview

**Project Name:** E-Commerce Backend Microservices  
**GitHub Repository:** https://github.com/shra1kumar25/e-commerce-complete

### Project Description

Developed an E-Commerce Backend application using a microservices architecture with Python and FastAPI.

The application consists of two independent microservices:

1. Product Service – Manages product information and inventory.
2. Order Service – Handles customer orders and communicates with Product Service.

MongoDB is used for database storage. Docker and Docker Compose are used for containerization and service orchestration.

GitHub Actions automates testing and Docker image building. Docker images are automatically published to GitHub Container Registry (GHCR).

### Project Objectives

- Build a backend using microservices architecture.
- Implement REST APIs using FastAPI.
- Integrate MongoDB with Python.
- Enable communication between independent services.
- Containerize services using Docker.
- Orchestrate containers using Docker Compose.
- Implement automated testing using Pytest.
- Configure CI/CD using GitHub Actions.
- Publish Docker images to GHCR.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| Uvicorn | ASGI application server |
| MongoDB | NoSQL database |
| PyMongo | Python-MongoDB integration |
| Pydantic | Request validation and schemas |
| HTTPX | Inter-service HTTP communication |
| Pytest | Automated testing |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Git | Version control |
| GitHub | Source code repository |
| GitHub Actions | CI/CD automation |
| GHCR | Docker image registry |
| Swagger UI | API documentation and testing |

---

## 3. Project Architecture

The application follows a microservices architecture.

### Architecture Flow

Customer / API Client  
↓  
Order Service – Port 8002  
↓  
HTTPX – Inter-service communication  
↓  
Product Service – Port 8005  
↓  
MongoDB – Port 27017

Both services communicate with MongoDB independently.

### Microservices Responsibilities

**Product Service**

- Create products.
- Retrieve all products.
- Retrieve individual products.
- Update product information.
- Delete products.
- Update product stock.

**Order Service**

- Create customer orders.
- Retrieve all orders.
- Retrieve individual orders.
- Cancel orders.
- Communicate with Product Service.
- Validate product availability.
- Calculate order totals.
- Deduct stock after successful order placement.

---

## 4. Project Folder Structure

```text
ecommerce-backend/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── product_service/
│   ├── Dockerfile
│   ├── __init__.py
│   └── app/
│       ├── __init__.py
│       ├── database.py
│       ├── main.py
│       ├── schemas.py
│       └── routes/
│           ├── __init__.py
│           └── products.py
│
├── order_service/
│   ├── Dockerfile
│   ├── __init__.py
│   └── app/
│       ├── __init__.py
│       ├── database.py
│       ├── main.py
│       ├── schemas.py
│       ├── routes/
│       │   ├── __init__.py
│       │   └── orders.py
│       └── services/
│           ├── __init__.py
│           └── product_client.py
│
├── tests/
│   └── test_schemas.py
│
├── requirements.txt
├── docker-compose.yml
└── .gitignore
```

---

## 5. Product Service Implementation

**Port:** 8005  
**Framework:** FastAPI  
**Database:** MongoDB

Product Service is responsible for product management and inventory operations.

### Implemented APIs

| HTTP Method | Endpoint | Function |
|---|---|---|
| POST | `/products/` | Create a product |
| GET | `/products/` | Retrieve all products |
| GET | `/products/{product_id}` | Retrieve a product |
| PUT | `/products/{product_id}` | Update a product |
| DELETE | `/products/{product_id}` | Delete a product |
| PATCH | `/products/{product_id}/stock` | Update product stock |

### Product Data

Example product:

```json
{
  "name": "HP Laptop",
  "description": "HP Pavilion 15",
  "price": 55000,
  "quantity": 10,
  "category": "Electronics"
}
```

### Concepts Implemented

- REST API development.
- HTTP methods.
- CRUD operations.
- Pydantic validation.
- MongoDB collections.
- Product inventory management.
- Dynamic URL parameters.
- JSON request and response handling.

---

## 6. Order Service Implementation

**Port:** 8002  
**Framework:** FastAPI  
**Database:** MongoDB

Order Service manages customer orders and communicates with Product Service.

### Implemented APIs

| HTTP Method | Endpoint | Function |
|---|---|---|
| POST | `/orders/` | Create an order |
| GET | `/orders/` | Retrieve all orders |
| GET | `/orders/{order_id}` | Retrieve an individual order |
| PATCH | `/orders/{order_id}/cancel` | Cancel an order |

### Example Order Request

```json
{
  "customer_name": "Rahul Kumar",
  "items": [
    {
      "product_id": "6b2802cf163c096894483bea",
      "quantity": 2
    }
  ]
}
```

### Order Processing Flow

1. Customer submits an order.
2. Order Service receives the request.
3. Order Service communicates with Product Service.
4. Product availability is checked.
5. Product price and requested quantity are validated.
6. Order total is calculated.
7. Product stock is deducted.
8. Order details are stored in MongoDB.
9. Order response is returned to the customer.

### Concepts Implemented

- REST API development.
- Request validation.
- Inter-service communication.
- HTTPX client integration.
- Business logic implementation.
- Order total calculation.
- Stock validation and deduction.
- MongoDB persistence.
- Exception handling.

---

## 7. MongoDB Integration

MongoDB is used as the database for both microservices.

### Database Configuration

**Product Database**

- Database: `ecommerce_products`
- Collection: `products`

**Order Database**

- Database: `ecommerce_orders`
- Collection: `orders`

### PyMongo

PyMongo is the Python library used to connect FastAPI services to MongoDB.

### Environment Variables

The services use environment variables for database configuration.

```python
import os
from pymongo import MongoClient

MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://localhost:27017"
)

client = MongoClient(MONGO_URL)
```

### Important Concepts

- NoSQL database.
- Documents and collections.
- MongoDB ObjectId.
- Database connection.
- Environment-based configuration.
- CRUD database operations.

---

## 8. Inter-Service Communication

One of the important implementations is communication between independent microservices.

### Technology Used

HTTPX

### Product Service URL Configuration

```python
import os

PRODUCT_SERVICE_URL = os.getenv(
    "PRODUCT_SERVICE_URL",
    "http://127.0.0.1:8005"
)
```

### Communication Flow

Order Service → HTTPX → Product Service → Product Database

Order Service requests product information from Product Service instead of directly accessing its database.

### Why Microservices?

- Independent service responsibilities.
- Easier maintenance.
- Independent development.
- Service-level separation.
- Independent containerization.
- Better scalability options.

---

## 9. Docker Implementation

Docker was implemented to package the application and its dependencies into containers.

### Docker Concepts

**Docker Image:** A packaged application template containing application code, dependencies, and runtime configuration.

**Docker Container:** A running instance of a Docker image.

**Dockerfile:** Instructions used to create a Docker image.

**Docker Compose:** A tool for defining and running multiple containers together.

### Product Service Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY product_service/ .

EXPOSE 8005

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8005"]
```

### Order Service Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY order_service/ .

EXPOSE 8002

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]
```

### Dockerfile Concepts Explained

- `FROM`: Selects the base image.
- `WORKDIR`: Sets the working directory.
- `COPY`: Copies application files.
- `RUN`: Executes commands during image creation.
- `EXPOSE`: Documents the application port.
- `CMD`: Defines the container startup command.

---

## 10. Docker Compose Implementation

Docker Compose was implemented to run all three containers together.

### Services

1. MongoDB
2. Product Service
3. Order Service

### Docker Compose Configuration

```yaml
services:
  mongodb:
    image: mongo:8
    container_name: ecommerce-mongodb
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
    restart: unless-stopped

  product_service:
    build:
      context: .
      dockerfile: product_service/Dockerfile
    container_name: ecommerce-product-service
    ports:
      - "8005:8005"
    environment:
      MONGO_URL: mongodb://mongodb:27017
    depends_on:
      - mongodb
    restart: unless-stopped

  order_service:
    build:
      context: .
      dockerfile: order_service/Dockerfile
    container_name: ecommerce-order-service
    ports:
      - "8002:8002"
    environment:
      MONGO_URL: mongodb://mongodb:27017
      PRODUCT_SERVICE_URL: http://product_service:8005
    depends_on:
      - mongodb
      - product_service
    restart: unless-stopped

volumes:
  mongodb_data:
```

### Important Docker Compose Concepts

**Service:** Defines an application container.

**Port Mapping:** Connects a host port to a container port.

**Environment Variables:** Configure services without hardcoding deployment-specific values.

**Volumes:** Persist database data beyond the lifecycle of a container.

**depends_on:** Controls service startup ordering. It does not by itself guarantee that a dependency is ready to accept connections.

**Docker Network:** Allows containers to communicate using service names.

### Docker Commands Used

Build containers:

```bash
docker compose build
```

Start containers:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs
```

Stop containers:

```bash
docker compose down
```

Stop containers without deleting persistent database volume:

```bash
docker compose down
```

---

## 11. Docker End-to-End Testing

Docker implementation was tested successfully.

### Running Containers

The following containers were running:

| Container | Port |
|---|---|
| ecommerce-mongodb | 27017 |
| ecommerce-product-service | 8005 |
| ecommerce-order-service | 8002 |

### Product Service Verification

Command:

```bash
curl http://localhost:8005/products/
```

Initial output:

```json
[]
```

### Order Service Verification

Command:

```bash
curl http://localhost:8002/orders/
```

Initial output:

```json
[]
```

### Product Creation Test

Created the following product:

```json
{
  "name": "HP Laptop",
  "description": "HP Pavilion 15",
  "price": 55000,
  "quantity": 10,
  "category": "Electronics"
}
```

Generated Product ID:

```text
6b2802cf163c096894483bea
```

### Order Creation Test

Created an order for:

- Customer: Rahul Kumar
- Product: HP Laptop
- Quantity: 2
- Unit Price: ₹55,000

Generated Order ID:

```text
6b2802fa594b6b65ac26794
```

Order total:

```text
₹110,000
```

Order status:

```text
placed
```

### Stock Deduction Verification

Initial stock:

```text
10
```

Ordered quantity:

```text
2
```

Remaining stock:

```text
8
```

**Result:** Successfully verified communication between Order Service and Product Service, including inventory deduction.

---

## 12. Automated Testing Using Pytest

Pytest was implemented to validate application schemas and input data.

### Test File

`tests/test_schemas.py`

### Implemented Test Cases

| Test Case | Expected Result |
|---|---|
| Valid product | Pass |
| Invalid product price | Validation error |
| Valid order item | Pass |
| Invalid order quantity | Validation error |
| Valid order | Pass |

### Testing Concepts

**Unit Testing:** Testing individual components independently.

**Validation Testing:** Checking whether input data satisfies defined constraints.

**Pydantic Validation:** Automatically validating data types and configured field restrictions.

**pytest.raises:** Verifying that invalid input produces the expected exception.

### Run Tests

```bash
python -m pytest -v
```

### Actual Test Result

```text
5 passed
```

All five automated tests passed successfully.

---

## 13. GitHub Actions – Continuous Integration (CI)

GitHub Actions was implemented to automate testing whenever code is pushed to the main branch or a pull request targets main.

### CI Workflow

File:

`.github/workflows/ci.yml`

### CI Stages

1. Checkout source code.
2. Set up Python 3.12.
3. Install dependencies.
4. Execute automated tests.

### CI Concepts

**Continuous Integration:** Automatically validates code changes through automated checks.

**GitHub Actions:** GitHub's workflow automation platform.

**Workflow:** Defines automated jobs and steps.

**Runner:** The machine that executes workflow jobs.

**Job:** A group of steps executed by a runner.

**Step:** An individual task inside a job.

### CI Result

GitHub Actions successfully executed the automated tests.

Status:

```text
Green – Tests Passed
```

---

## 14. Continuous Delivery (CD) – GHCR

Implemented automated Docker image publishing using GitHub Container Registry.

### What is GHCR?

GitHub Container Registry is a registry used to store and distribute Docker container images.

### Publishing Flow

Developer pushes code to GitHub  
↓  
GitHub Actions starts  
↓  
Automated tests execute  
↓  
Tests pass  
↓  
Docker images are built  
↓  
Images are pushed to GHCR

### Published Docker Images

Product Service:

```text
ghcr.io/shra1kumar25/ecommerce-product:latest
```

Order Service:

```text
ghcr.io/shra1kumar25/ecommerce-order:latest
```

### GitHub Actions Workflow Configuration

The workflow includes:

```yaml
permissions:
  contents: read
  packages: write
```

The publish job depends on the test job:

```yaml
publish:
  needs: test
```

Publishing is restricted to pushes to the main branch:

```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

### GHCR Authentication

The workflow uses GitHub's built-in token:

```bash
echo "${{ secrets.GITHUB_TOKEN }}" | docker login ghcr.io -u "${{ github.actor }}" --password-stdin
```

### Docker Image Publishing

Product Service:

```bash
docker build -f product_service/Dockerfile \
  -t ghcr.io/${{ github.repository_owner }}/ecommerce-product:latest .

docker push ghcr.io/${{ github.repository_owner }}/ecommerce-product:latest
```

Order Service:

```bash
docker build -f order_service/Dockerfile \
  -t ghcr.io/${{ github.repository_owner }}/ecommerce-order:latest .

docker push ghcr.io/${{ github.repository_owner }}/ecommerce-order:latest
```

### GHCR Permission Issue – Resolution

Initially, the image push returned:

```text
error from registry: denied
```

The issue was addressed by:

1. Enabling Read and write permissions under GitHub Actions workflow permissions.
2. Configuring repository access under the GHCR package's Manage Actions access settings.
3. Granting the repository Write permission.
4. Rerunning the GitHub Actions workflow.

Final result:

```text
Build and publish Product Service – Successful
Build and publish Order Service – Successful
```

The CI/CD workflow completed successfully.

---

## 15. Git and GitHub Implementation

Git was used for version control and GitHub for remote repository management.

### Git Commands Used

Check working tree:

```bash
git status
```

Stage changes:

```bash
git add .
```

Commit changes:

```bash
git commit -m "Commit message"
```

Push changes:

```bash
git push origin main
```

### Important Commits

**Docker implementation**

```text
e615f8b
Add Docker support for ecommerce microservices
```

**CI and automated tests**

```text
ab3ee82
Add GitHub Actions CI and automated tests
```

**GHCR publishing**

```text
fddceef
Add Docker image publishing to GHCR
```

### Repository

https://github.com/shra1kumar25/e-commerce-complete

---

## 16. Requirements and Dependencies

File: `requirements.txt`

```text
fastapi
uvicorn
pymongo
httpx
pydantic
pytest
```

### Dependency Explanation

- FastAPI – API framework.
- Uvicorn – Runs FastAPI applications.
- PyMongo – MongoDB connection.
- HTTPX – HTTP communication between services.
- Pydantic – Request and data validation.
- Pytest – Automated testing.

---

## 17. API Documentation and Swagger

FastAPI automatically generates interactive API documentation.

### Swagger URLs

Product Service:

http://localhost:8005/docs

Order Service:

http://localhost:8002/docs

### Swagger Features

- View available endpoints.
- Understand request schemas.
- Execute API requests.
- Submit JSON request bodies.
- Inspect response status codes.
- Validate API behavior.

---

## 18. Important Backend and DevOps Concepts Learned

| Concept | Understanding |
|---|---|
| Microservices | Application divided into independent services |
| REST API | Communication through HTTP methods and endpoints |
| CRUD | Create, Read, Update and Delete operations |
| MongoDB | NoSQL document database |
| PyMongo | Python integration with MongoDB |
| Pydantic | Data validation |
| HTTPX | HTTP communication between services |
| Docker | Containerization |
| Docker Image | Packaged application template |
| Docker Container | Running application instance |
| Dockerfile | Image build instructions |
| Docker Compose | Multi-container management |
| Volume | Persistent storage |
| Environment Variables | External application configuration |
| Pytest | Automated testing |
| CI | Automated integration checks |
| CD | Automated delivery of build artifacts |
| GitHub Actions | Workflow automation |
| GHCR | Container image registry |
| Git | Version control |
| GitHub | Remote source code hosting |

---

## 19. How to Run the Project Locally

### Step 1 – Open Ubuntu

```bash
cd ~/ecommerce-backend
```

### Step 2 – Activate Virtual Environment

```bash
source venv/bin/activate
```

### Step 3 – Start Docker Services

```bash
docker compose up -d
```

### Step 4 – Verify Containers

```bash
docker compose ps
```

### Step 5 – Open Swagger

Product Service:

http://localhost:8005/docs

Order Service:

http://localhost:8002/docs

### Step 6 – Run Automated Tests

```bash
python -m pytest -v
```

### Step 7 – Stop Containers

```bash
docker compose down
```

---

## 20. Project Completion Status

| Implementation | Status |
|---|---|
| FastAPI Product Service | Completed |
| FastAPI Order Service | Completed |
| MongoDB Integration | Completed |
| Product CRUD APIs | Completed |
| Order APIs | Completed |
| Inter-Service Communication | Completed |
| Stock Deduction | Tested successfully |
| Dockerfiles | Completed |
| Docker Compose | Completed |
| Docker End-to-End Testing | Passed |
| Pytest Automated Tests | 5 Passed |
| GitHub Repository | Updated |
| GitHub Actions CI | Passed |
| GHCR Docker Image Publishing | Passed |
| Package Permissions | Configured |
| Cloud Deployment | Not yet implemented |

---

## 21. Future Enhancements

The following are potential improvements, not yet completed implementations.

1. Deploy microservices to AWS EC2 or Google Compute Engine.
2. Configure a production MongoDB database.
3. Add MongoDB authentication and secure environment configuration.
4. Add API authentication and role-based access control.
5. Add structured application logging.
6. Add health-check endpoints and container health checks.
7. Improve service resilience with timeout and retry handling.
8. Add more API integration tests.
9. Add Docker image version tags instead of relying only on `latest`.
10. Add security scanning for dependencies and Docker images.
11. Add monitoring and centralized logging.
12. Implement production deployment automation.

---

## 22. Interview Explanation

### Explain the Project in 1–2 Minutes

I developed an E-Commerce Backend using Python and FastAPI with a microservices architecture.

The application consists of two independent services: Product Service and Order Service. Product Service manages product information and inventory, while Order Service manages customer orders and communicates with Product Service using HTTPX.

MongoDB is used as the database, and PyMongo handles database connectivity.

I containerized both services using Docker and configured Docker Compose to run the services along with MongoDB.

I also implemented automated schema tests using Pytest and configured GitHub Actions for Continuous Integration.

Finally, I extended the workflow to build and publish both Docker images automatically to GitHub Container Registry after successful tests.

The application has been tested locally using Docker, and the CI/CD image publishing workflow has completed successfully.

Cloud deployment is the next planned milestone.

### Common Interview Questions

**1. Why did you choose microservices?**

To separate business responsibilities into independent services, making development and maintenance easier.

**2. Why FastAPI?**

FastAPI provides high-performance API development, automatic Swagger documentation, and Pydantic integration.

**3. Why MongoDB?**

MongoDB stores data as flexible documents and integrates with Python through PyMongo.

**4. How do services communicate?**

Order Service uses HTTPX to send HTTP requests to Product Service.

**5. Why Docker?**

Docker packages applications and their dependencies into portable containers.

**6. Why Docker Compose?**

It manages multiple related containers through one configuration file.

**7. What is CI?**

Continuous Integration automatically tests and validates code changes.

**8. What is CD in this project?**

The GitHub Actions workflow automatically builds and publishes Docker images to GHCR after successful tests.

**9. What happens when a customer places an order?**

Order Service validates the request, checks product availability through Product Service, calculates the order total, deducts stock, and stores the order.

**10. Is the project deployed to the cloud?**

Not yet. It currently runs locally through Docker Compose, and its Docker images are published to GHCR. Cloud deployment is the next milestone.

---

## 23. Final Project Summary

Successfully developed and tested an E-Commerce Backend using Python, FastAPI, MongoDB, and a microservices architecture.

Implemented Product and Order services with REST APIs, inter-service communication, inventory management, and MongoDB persistence.

Containerized the application using Docker and Docker Compose, verified end-to-end order processing, and achieved five passing automated tests.

Configured GitHub Actions for CI and automated Docker image publishing to GHCR, with both image publishing jobs completing successfully.

**Current achievement: Local Docker deployment + automated CI/CD + GHCR image publishing.**

**Next milestone: Production cloud deployment.**

# Profile PDF Microservices Platform

Mini backend project with async REST API, PDF generation, and file storage.

- **Auth-Service**: register/login users (name, surname, email, DOB, password)  
- **PDF-Service**: generate user profile PDF  
- **PDF-Saver**: save PDFs to S3 via SQS (LocalStack)  
- Services communicate via JWT and SQS only  

## Tech Stack
- FastAPI (async)  
- PostgreSQL + SQLAlchemy 2.0 (asyncpg)  
- Alembic for migrations  
- Docker + Docker Compose  
- LocalStack for SQS & S3  
- pytest for tests  

## Run
1. Create `.env` with DB & AWS vars.

2. Start services:  
```bash
docker compose up --build
```

# API

## http://localhost:8000/docs#
- POST /register
- POST /login

## http://localhost:8001/docs#
- POST /send-sqs (JWT required)


# Check uploaded PDFs:
```bash
pip instasll awscli-local awscli
```

```bash
awslocal s3 ls s3://pdf-bucket
```

# Testing
```bash
docker compose -f docker-compose.override.yml up --build
```
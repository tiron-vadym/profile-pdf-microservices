FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y postgresql-client netcat-openbsd && \
    rm -rf /var/lib/apt/lists/*

COPY . .
COPY requirements.txt .
COPY requirements-dev.txt .

RUN pip install -r requirements.txt \
    && pip install -r requirements-dev.txt

ENV PYTHONPATH=/app

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --no-cache-dir pytest

COPY . /app

CMD ["sh", "-c", "pytest -q && python scripts/validate_catalog.py --check"]

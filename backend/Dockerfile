
# syntax=docker/dockerfile:1

FROM python:3.12-slim

WORKDIR /app

COPY backend/requirements.txt .

ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=10

RUN --mount=type=cache,target=/root/.cache/pip \
    pip install torch --index-url https://download.pytorch.org/whl/cpu && \
    pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}"]

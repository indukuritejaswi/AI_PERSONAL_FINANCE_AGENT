
FROM python:3.12-slim

WORKDIR /app

COPY frontend/requirements.txt .
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=10

RUN pip install --no-cache-dir -r requirements.txt

COPY frontend/ ./frontend/
COPY pages/ ./pages/

EXPOSE 8501

CMD ["streamlit", "run", "frontend/app.py", "--server.address", "0.0.0.0", "--server.port", "8501"]

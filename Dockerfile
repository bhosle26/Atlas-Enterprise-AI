FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /srv

COPY requirements.txt .

RUN pip install --no-cache-dir --default-timeout=120 --retries=10 -r requirements.txt \
    && useradd -r -u 10001 atlas \
    && mkdir -p /srv/storage/uploads \
    && chown -R atlas:atlas /srv/storage

COPY app ./app
COPY worker ./worker
COPY scripts ./scripts

USER atlas

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]

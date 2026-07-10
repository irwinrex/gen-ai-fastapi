FROM python:3.12-slim AS builder

RUN pip install --no-cache-dir --upgrade pip
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.12-slim

RUN groupadd -r app && useradd -r -g app -d /app -s /bin/false app

WORKDIR /app
COPY --from=builder /usr/local /usr/local
COPY . .

RUN chown -R app:app /app

USER app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

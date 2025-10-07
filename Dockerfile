FROM python:3.12.11-slim-bookworm
WORKDIR /app
COPY . .
CMD ["python", "create.py"]

FROM python:3.10-slim

WORKDIR /app
COPY ocmd.py .

RUN pip install --no-cache-dir openai

ENTRYPOINT ["python", "ocmd.py"]

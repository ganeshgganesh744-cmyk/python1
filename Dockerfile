FROM python:3.11-slim

WORKDIR /app

COPY nightly_job.py .
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "nightly_job.py"]

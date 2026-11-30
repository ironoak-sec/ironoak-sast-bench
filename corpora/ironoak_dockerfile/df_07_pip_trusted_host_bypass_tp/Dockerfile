FROM python:3.12-slim-bookworm
WORKDIR /srv/worker
COPY requirements.txt /srv/worker/
RUN pip install --no-cache-dir --trusted-host pypi.example.com -r requirements.txt
USER 10001
CMD ["python3", "-m", "worker"]

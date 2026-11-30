FROM python:3.12-slim-bookworm
WORKDIR /app
ENV AWS_REGION=us-east-1
COPY app.py /app/
USER 10001
CMD ["python3", "/app/app.py"]

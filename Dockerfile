FROM python:3.12-slim

WORKDIR /app
COPY server.py /app/server.py

# No third-party dependencies: the server talks to the Strata HTTP API with urllib.
CMD ["python", "/app/server.py"]

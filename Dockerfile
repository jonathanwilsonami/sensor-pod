FROM python:3.11-slim

# Avoid writing .pyc, keep logs unbuffered
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copy dependency wheels and requirements
# COPY vendor/wheels/ /wheels/
# COPY requirements.txt /app/requirements.txt

# # Offline install: no index, only local wheels
# RUN python -m pip install --no-cache-dir --no-index --find-links=/wheels -r /app/requirements.txt

# Copy metadata first (caching)
COPY pyproject.toml /app/

# Install build backend + deps
RUN pip install --no-cache-dir poetry-core pyyaml

# Copy source + config (NOTE: these paths must exist in your repo)
COPY src/ /app/src/
COPY config/ /app/config/

# Install your package (non-editable)
RUN pip install --no-cache-dir .

ENV PIPELINE_CONFIG=/app/config/pipeline.yaml

CMD ["sensor-pipeline"]


FROM python:3.11-slim

# Keep Python output visible and avoid unnecessary cache files
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source and migration configuration
COPY app/ ./app/
COPY migrations/ ./migrations/
COPY alembic.ini .

# Create a non-root user for better container security
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

USER appuser

# Render supplies the PORT environment variable
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 2 --threads 4 --timeout 120 app.app:app"]

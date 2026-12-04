
# 1. Use a trusted Python base image
FROM python:3.12-slim

# 2. Set application directory
WORKDIR /app

# 3. Configure Python
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 4. Install production dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt \
    && pip check

# 5. Create a non-root application user
RUN groupadd --system appgroup \
    && useradd --system --gid appgroup --no-create-home appuser

# 6. Copy application code with correct ownership
COPY --chown=appuser:appgroup app.py .

# 7. Run application as non-root user
USER appuser

# 8. Document application port
EXPOSE 5000

# 9. Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3)" || exit 1

# 10. Start production server
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "--error-logfile", "-", "app:app"]


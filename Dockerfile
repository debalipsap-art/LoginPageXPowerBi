FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=10000
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt && gunicorn --version
COPY app.py analytics_summit.py ./
COPY templates/ ./templates/
COPY static/ ./static/
COPY data/superstore.csv ./data/superstore.csv
USER 10001:10001
EXPOSE 10000
CMD ["sh", "-c", "exec gunicorn --no-control-socket --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120 --access-logfile - app:app"]
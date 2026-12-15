FROM python:3.13-slim
WORKDIR /srv
COPY apps/api/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY apps/api ./apps/api
COPY apps/studio ./apps/studio
COPY content ./content
COPY migrations ./migrations
COPY alembic.ini .
USER 10001
CMD ["sh", "-c", "python -m alembic upgrade head && exec python -m uvicorn apps.api.main:app --host 0.0.0.0 --port 8000"]

"""Celery app. Long jobs (ingestion, OCR, embeddings, eval runs) become tasks here."""

from celery import Celery

from mizan.settings import get_settings

_redis = get_settings().redis_url
celery_app = Celery("mizan", broker=_redis, backend=_redis)
celery_app.conf.update(task_serializer="json", result_serializer="json", accept_content=["json"])


@celery_app.task(name="mizan.ping")
def ping() -> str:
    """Smoke-test task: proves the worker receives and runs jobs."""
    return "pong"

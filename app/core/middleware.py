import uuid
import logging
from fastapi import Request, responses


logger = logging.getLogger(__name__)


async def request_logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id

    logger.info("request_started", extra={"request_id": request_id})

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id

    return response

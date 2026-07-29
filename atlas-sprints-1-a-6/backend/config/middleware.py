import logging
import uuid

logger = logging.getLogger(__name__)


class RequestIdMiddleware:
    """Adds a correlation id without recording request bodies or credentials."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        response = self.get_response(request)
        response["X-Request-ID"] = request.request_id
        logger.info("request_complete", extra={"request_id": request.request_id, "path": request.path, "status_code": response.status_code})
        return response

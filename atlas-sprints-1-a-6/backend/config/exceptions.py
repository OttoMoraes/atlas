from rest_framework.views import exception_handler


def problem_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return response
    detail = response.data.get("detail", "A solicitação não pôde ser concluída.") if isinstance(response.data, dict) else "A solicitação não pôde ser concluída."
    errors = response.data if isinstance(response.data, dict) else None
    response.data = {"type": "about:blank", "title": "Erro de validação" if response.status_code == 400 else "Erro na solicitação", "status": response.status_code, "detail": str(detail), "errors": errors}
    return response


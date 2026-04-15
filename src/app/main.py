from src.app.errors import AppError
from src.app.logger import get_logger

logger = get_logger(__name__)


def get_message(name: str) -> str:
    cleaned_name = name.strip()

    if not cleaned_name:
        raise AppError(
            code="EMPTY_NAME",
            message="name 不能为空",
            retryable=False,
        )

    return f"hello {cleaned_name}"


def main() -> None:
    trace_id = "local-dev"

    logger.info(
        "hello service started",
        extra={"event": "service_start", "trace_id": trace_id},
    )

    try:
        message = get_message("git workflow")

        logger.info(
            "message generated successfully",
            extra={"event": "message_generated", "trace_id": trace_id},
        )

        print(message)

    except AppError as exc:
        logger.error(
            "application error occurred",
            extra={
                "event": "application_error",
                "trace_id": trace_id,
                "error_code": exc.code,
                "retryable": exc.retryable,
            },
        )
        print(exc.to_dict())

    except Exception:
        logger.exception(
            "unexpected error occurred",
            extra={"event": "unexpected_error", "trace_id": trace_id},
        )
        print(
            {
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": "internal server error",
                    "retryable": True,
                }
            }
        )


if __name__ == "__main__":
    main()

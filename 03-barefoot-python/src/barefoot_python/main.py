import json
from typing import Any

from .config import get_settings


def build_startup_payload() -> dict[str, Any]:
    settings = get_settings()
    return {
        "app_name": settings.app_name,
        "environment": settings.environment,
        "debug": settings.debug,
        "log_level": settings.log_level,
    }


def main() -> None:
    print(json.dumps(build_startup_payload(), indent=2))


if __name__ == "__main__":
    main()

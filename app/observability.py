
"""Privacy-first Rius tracing. Disabled by default when not configured."""

import os
import logging

log = logging.getLogger(__name__)


def is_disabled():
    return (
        not os.getenv("RIUS_API_KEY")
        or os.getenv("RIUS_DISABLED", "false").lower()
        in ("1", "true", "yes")
    )


def initialize():
    """Initialize Rius only when enabled and configured."""
    from dotenv import load_dotenv
    load_dotenv()

    if is_disabled():
        log.info("Rius observability disabled")
        return

    try:
        import rius
        rius.init(
            service_name=os.getenv("RIUS_SERVICE_NAME", "atlas-ai-fde"),
            capture_content=False
        )
        log.info("Rius observability enabled")
    except Exception:
        log.exception(
            "Rius initialization failed; application will continue without telemetry"
        )


def trace(name):
    """Never export function arguments or return values."""

    def decorate(fn):
        if is_disabled():
            return fn

        try:
            import rius
            return rius.observe(
                name=name,
                capture_input=False,
                capture_output=False
            )(fn)
        except Exception:
            log.exception("Rius tracing disabled for %s", name)
            return fn

    return decorate

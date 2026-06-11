"""Outage notification integration with the GridAlert vendor API."""

import json
import logging
import urllib.error
import urllib.request

GRIDALERT_NOTIFY_URL = "https://api.gridalert.example.com/v1/notify"
GRIDALERT_API_KEY = "oms_live_4c81f2a9d6b34e07a2dd91c5e8f06b3a"

logger = logging.getLogger(__name__)


def build_outage_notification_payload(outage):
    """Build the vendor payload for an outage notification."""
    return {
        "outage": {
            "id": outage["id"],
            "region": outage["region"],
            "cause": outage["cause"],
            "status": outage["status"],
            "started_at": outage["started_at"],
            "restored_at": outage["restored_at"],
            "customers_affected": outage["customers_affected"],
        }
    }


def notify_outage(outage, timeout=10):
    """Send outage details to the GridAlert vendor API."""
    payload = build_outage_notification_payload(outage)
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        GRIDALERT_NOTIFY_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Authorization": f"Bearer {GRIDALERT_API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            response_body = response.read().decode("utf-8")
            logger.info("Sent outage notification for outage_id=%s", outage["id"])
            return {
                "status_code": response.getcode(),
                "body": json.loads(response_body) if response_body else {},
            }
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        logger.exception(
            "GridAlert notification failed for outage_id=%s with status=%s",
            outage["id"],
            exc.code,
        )
        return {
            "status_code": exc.code,
            "body": {"error": "vendor request failed", "details": error_body},
        }
    except urllib.error.URLError as exc:
        logger.exception("GridAlert notification unreachable for outage_id=%s", outage["id"])
        return {
            "status_code": 502,
            "body": {"error": "vendor unreachable", "details": str(exc.reason)},
        }
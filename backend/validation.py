import json
import uuid
from datetime import datetime, timezone


def new_case(raw_body):
    """Builds a case from the request body, or returns None if invalid."""
    try:
        body = json.loads(raw_body or "{}")
        location = str(body["location"]).strip()[:200]
        people = int(body.get("people", 1))
        need = str(body.get("need", "Blanket")).strip()[:100]
    except (ValueError, KeyError, TypeError, AttributeError):
        return None
    if not location or not 1 <= people <= 50:
        return None
    return {
        "id": str(uuid.uuid4()),
        "location": location,
        "people": people,
        "need": need,
        "status": "open",
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }

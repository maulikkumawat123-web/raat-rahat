from database import add_case, change_status, list_cases
from notify import alert_volunteers
from responses import reply
from validation import new_case

TRANSITIONS = {
    "POST /cases/{id}/claim": ("open", "claimed"),
    "POST /cases/{id}/done": ("claimed", "done"),
}


def lambda_handler(event, context):
    route = event.get("routeKey")

    if route == "GET /cases":
        return reply(200, list_cases())

    if route == "POST /cases":
        case = new_case(event.get("body"))
        if not case:
            return reply(400, {"error": "Invalid data"})
        add_case(case)
        alert_volunteers(case)
        return reply(201, case)

    if route in TRANSITIONS:
        case_id = (event.get("pathParameters") or {}).get("id")
        old, new = TRANSITIONS[route]
        if not change_status(case_id, old, new):
            return reply(409, {"error": "Case is not available"})
        return reply(200, {"id": case_id, "status": new})

    return reply(404, {"error": "Route not found"})

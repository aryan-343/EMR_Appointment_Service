# main.py

from fastapi import FastAPI, Query
from typing import Optional
from appointment_service import (
    get_appointments,
    update_appointment_status
)

app = FastAPI(title="EMR Appointment Service")

# -------------------------
# REST: GET appointments
# -------------------------
@app.get("/appointments")
def fetch_appointments(
    date: Optional[str] = Query(default=None),
    status: Optional[str] = Query(default=None),
):
    filters = {}
    if date:
        filters["date"] = date
    if status:
        filters["status"] = status

    return get_appointments(filters if filters else None)


# -------------------------
# REST: UPDATE status
# -------------------------
@app.put("/appointments/{appointment_id}/status")
def change_status(appointment_id: int, status: str):
    updated = update_appointment_status(appointment_id, status)
    if not updated:
        return {"error": "Appointment not found"}

    return updated

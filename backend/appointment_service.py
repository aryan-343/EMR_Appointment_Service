# appointment_service.py

from datetime import date

# -----------------------------
# Mock Database (Aurora Simulation)
# -----------------------------

appointments_db = [
    {
        "id": 1,
        "name": "John Doe",
        "date": "2026-01-18",
        "time": "09:00",
        "duration": 30,
        "doctorName": "Dr. Smith",
        "status": "Upcoming",
        "mode": "Online"
    },
    {
        "id": 2,
        "name": "Jane Roe",
        "date": "2026-01-18",
        "time": "10:00",
        "duration": 20,
        "doctorName": "Dr. Adams",
        "status": "Confirmed",
        "mode": "Offline"
    },
    {
        "id": 3,
        "name": "Alex Brown",
        "date": "2026-01-17",
        "time": "11:00",
        "duration": 40,
        "doctorName": "Dr. Smith",
        "status": "Completed",
        "mode": "Online"
    },
    {
        "id": 4,
        "name": "Emily Clark",
        "date": "2026-01-19",
        "time": "09:30",
        "duration": 30,
        "doctorName": "Dr. Patel",
        "status": "Scheduled",
        "mode": "Offline"
    },
    {
        "id": 5,
        "name": "Michael Lee",
        "date": "2026-01-19",
        "time": "14:00",
        "duration": 60,
        "doctorName": "Dr. Adams",
        "status": "Upcoming",
        "mode": "Online"
    },
    {
        "id": 6,
        "name": "Sara Wilson",
        "date": "2026-01-16",
        "time": "15:00",
        "duration": 30,
        "doctorName": "Dr. Patel",
        "status": "Cancelled",
        "mode": "Offline"
    },
    {
        "id": 7,
        "name": "Tom Hardy",
        "date": "2026-01-18",
        "time": "16:00",
        "duration": 20,
        "doctorName": "Dr. Smith",
        "status": "Upcoming",
        "mode": "Online"
    },
    {
        "id": 8,
        "name": "Olivia Green",
        "date": "2026-01-20",
        "time": "12:00",
        "duration": 45,
        "doctorName": "Dr. Adams",
        "status": "Scheduled",
        "mode": "Offline"
    },
    {
        "id": 9,
        "name": "Noah White",
        "date": "2026-01-15",
        "time": "10:30",
        "duration": 30,
        "doctorName": "Dr. Patel",
        "status": "Completed",
        "mode": "Online"
    },
    {
        "id": 10,
        "name": "Emma Black",
        "date": "2026-01-18",
        "time": "13:00",
        "duration": 25,
        "doctorName": "Dr. Smith",
        "status": "Confirmed",
        "mode": "Offline"
    }
]

# -----------------------------
# Query: getAppointments
# -----------------------------
def get_appointments(filters=None):
    """
    Simulates a GraphQL Query resolver.
    filters = { "date": "YYYY-MM-DD", "status": "Upcoming" }
    """
    results = appointments_db

    if filters:
        if "date" in filters:
            results = [a for a in results if a["date"] == filters["date"]]

        if "status" in filters:
            results = [a for a in results if a["status"] == filters["status"]]

    return results


# -----------------------------
# Mutation: updateAppointmentStatus
# -----------------------------
def update_appointment_status(appointment_id, new_status):
    """
    Simulates a GraphQL Mutation.
    """

    for appointment in appointments_db:
        if appointment["id"] == appointment_id:
            appointment["status"] = new_status

            # 🔔 In real AppSync:
            # 1. This mutation would write to Aurora via a transaction.
            # 2. An AppSync Subscription would be triggered here,
            #    pushing real-time updates to all connected clients.

            return appointment

    return None

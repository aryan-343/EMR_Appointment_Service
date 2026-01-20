import React, { useEffect, useState } from "react";

/**
 * Live Backend URL (Render)
 */
const API_BASE = "https://emr-appointment-service.onrender.com";

/**
 * Fetch appointments from backend
 */
const fetchAppointments = async (filters = {}) => {
  const query = new URLSearchParams(filters).toString();
  const response = await fetch(`${API_BASE}/appointments?${query}`);
  return response.json();
};

/**
 * Update appointment status
 */
const updateAppointmentStatus = async (id, status) => {
  await fetch(
    `${API_BASE}/appointments/${id}/status?status=${status}`,
    { method: "PUT" }
  );
};

export default function AppointmentManagementView() {
  const [appointments, setAppointments] = useState([]);
  const [selectedDate, setSelectedDate] = useState(null);
  const [activeTab, setActiveTab] = useState("Upcoming");

  // -----------------------------
  // Initial Load
  // -----------------------------
  useEffect(() => {
    fetchAppointments().then(setAppointments);
  }, []);

  // -----------------------------
  // Calendar Click Handler
  // -----------------------------
  const handleDateClick = (date) => {
    setSelectedDate(date);
    fetchAppointments({ date }).then(setAppointments);
  };

  // -----------------------------
  // Tab Filtering Logic
  // -----------------------------
  const today = new Date().toISOString().split("T")[0];

  const filteredAppointments = appointments.filter((appt) => {
    if (activeTab === "Today") {
      return appt.date === today;
    }
    if (activeTab === "Upcoming") {
      return appt.date >= today && appt.status !== "Completed";
    }
    if (activeTab === "Past") {
      return appt.date < today || appt.status === "Completed";
    }
    return true;
  });

  // -----------------------------
  // Status Update Handler
  // -----------------------------
  const handleStatusChange = async (id, status) => {
    await updateAppointmentStatus(id, status);
    const refreshed = await fetchAppointments(
      selectedDate ? { date: selectedDate } : {}
    );
    setAppointments(refreshed);
  };

  return (
    <div className="flex p-6 gap-6">
      {/* Left Panel (Calendar) */}
      <div className="w-1/4 bg-white shadow rounded p-4">
        <h2 className="font-bold mb-4">Calendar</h2>
        {["2026-01-18", "2026-01-19", "2026-01-20"].map((date) => (
          <button
            key={date}
            className="block w-full mb-2 p-2 bg-gray-100 rounded hover:bg-blue-200"
            onClick={() => handleDateClick(date)}
          >
            {date}
          </button>
        ))}
      </div>

      {/* Right Panel */}
      <div className="w-3/4">
        {/* Tabs */}
        <div className="flex gap-4 mb-4">
          {["Upcoming", "Today", "Past"].map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-4 py-2 rounded ${
                activeTab === tab
                  ? "bg-blue-500 text-white"
                  : "bg-gray-200"
              }`}
            >
              {tab}
            </button>
          ))}
        </div>

        {/* Appointments */}
        <div className="space-y-4">
          {filteredAppointments.map((appt) => (
            <div
              key={appt.id}
              className="p-4 bg-white shadow rounded flex justify-between"
            >
              <div>
                <h3 className="font-semibold">{appt.name}</h3>
                <p>
                  {appt.date} | {appt.time}
                </p>
                <p>{appt.doctorName}</p>
                <p>Status: {appt.status}</p>
              </div>

              <div className="flex gap-2">
                <button
                  onClick={() =>
                    handleStatusChange(appt.id, "Confirmed")
                  }
                  className="px-3 py-1 bg-green-500 text-white rounded"
                >
                  Confirm
                </button>
                <button
                  onClick={() =>
                    handleStatusChange(appt.id, "Cancelled")
                  }
                  className="px-3 py-1 bg-red-500 text-white rounded"
                >
                  Cancel
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}


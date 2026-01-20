# EMR Appointment Scheduling & Queue Management

## GraphQL Design (Simulated)

### Query: getAppointments
```graphql
query GetAppointments($date: String, $status: String) {
  getAppointments(date: $date, status: $status) {
    id
    name
    date
    time
    duration
    doctorName
    status
    mode
  }
}


mutation UpdateAppointmentStatus($id: ID!, $status: String!) {
  updateAppointmentStatus(id: $id, status: $status) {
    id
    status
  }
}

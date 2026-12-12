using Clinic.App.Patients;

namespace Clinic.App.Appointments;

public class Appointment(int patientId, DateTime start)
{
    public int PatientId { get; } = patientId;
    public DateTime Start { get; } = start;
}

public class AppointmentService
{
    private readonly List<Appointment> _appointments = new();

    public Appointment Book(Patient patient, DateTime start)
    {
        var appointment = new Appointment(patient.Id, start);
        _appointments.Add(appointment);
        AppointmentAudit.Write($"booked patient {patient.Id} at {start:t}");
        return appointment;
    }

    public IEnumerable<Appointment> On(DateOnly day) => _appointments.Where(a => DateOnly.FromDateTime(a.Start) == day);

    public IEnumerable<Appointment> Of(Patient patient) => _appointments.Where(a => a.PatientId == patient.Id);
}

internal static class AppointmentAudit
{
    public static void Write(string message) =>
        File.AppendAllText("audit.log", $"{DateTime.UtcNow:O} appointments {message}\n");
}

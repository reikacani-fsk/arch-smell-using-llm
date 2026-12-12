using Clinic.App.Appointments;
using Clinic.App.Patients;

namespace Clinic.App.Integration;

public class RegisterPatient(string name)
{
    public string Name { get; } = name;
}

public class FindPatient(int id)
{
    public int Id { get; } = id;
}

public class BookAppointment(int patientId, DateTime start)
{
    public int PatientId { get; } = patientId;
    public DateTime Start { get; } = start;
}

public class UnknownMessageException(object message) : Exception($"unknown message {message}");

public class MessageGateway
{
    private readonly PatientService _patients = new();
    private readonly AppointmentService _appointments = new();

    public object? Handle(object message) => message switch
    {
        RegisterPatient m => _patients.Register(m.Name),
        FindPatient m => _patients.Find(m.Id),
        BookAppointment m => _appointments.Book(_patients.Find(m.PatientId)!, m.Start),
        _ => throw new UnknownMessageException(message),
    };
}

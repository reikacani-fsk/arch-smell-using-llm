using Clinic.App.Appointments;
using Clinic.App.Patients;

namespace Clinic.App.Reports;

public class DailyReport
{
    public string Build(AppointmentService appointments, PatientService patients, DateOnly day)
    {
        var lines = appointments.On(day).Select(a => $"{a.Start:t} {patients.Find(a.PatientId)?.Name}").ToList();
        ReportAudit.Write($"built report for {day} with {lines.Count} entries");
        return string.Join("\n", lines);
    }

    public void Save(string report, string path) => File.WriteAllText(path, report);
}

public class PatientHistory
{
    public string Build(AppointmentService appointments, PatientService patients, int patientId)
    {
        var patient = patients.Find(patientId) ?? throw new ArgumentException($"unknown patient {patientId}");
        var visits = appointments.Of(patient).Select(a => $"{a.Start:g}").ToList();
        ReportAudit.Write($"built history of patient {patientId} with {visits.Count} entries");
        return string.Join("\n", visits.Prepend(patient.Name));
    }
}

internal static class ReportAudit
{
    public static void Write(string message) =>
        File.AppendAllText("audit.log", $"{DateTime.UtcNow:O} reports {message}\n");
}

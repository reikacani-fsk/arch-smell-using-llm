using System.Text;

namespace Shop.Core.Common;

public class SmtpSettings(string host, int port)
{
    public string Host { get; } = host;
    public int Port { get; } = port;
}

public class EmailSender
{
    private readonly SmtpSettings _settings;

    public EmailSender(SmtpSettings settings) => _settings = settings;

    public void Send(string to, string body) => Console.WriteLine($"[{_settings.Host}:{_settings.Port}] {to}: {body}");
}

public class CsvOptions(char separator)
{
    public char Separator { get; } = separator;
}

public class CsvExporter
{
    private readonly CsvOptions _options;

    public CsvExporter(CsvOptions options) => _options = options;

    public string Write(IEnumerable<string[]> rows) => string.Join("\n", rows.Select(r => string.Join(_options.Separator, r)));
}

public static class Crc32
{
    public static uint Compute(byte[] data)
    {
        uint crc = 0xFFFFFFFF;
        foreach (var b in data) crc = Crc32Table.Entries[(crc ^ b) & 0xFF] ^ (crc >> 8);
        return ~crc;
    }

    public static uint Compute(string text) => Compute(Encoding.UTF8.GetBytes(text));
}

internal static class Crc32Table
{
    public static readonly uint[] Entries = Enumerable.Range(0, 256).Select(n =>
    {
        var c = (uint)n;
        for (var k = 0; k < 8; k++) c = (c & 1) != 0 ? 0xEDB88320 ^ (c >> 1) : c >> 1;
        return c;
    }).ToArray();
}

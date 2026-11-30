using System.IO;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10Files
    {
        public string ReadDoc(string serial)
        {
            var full = Path.Combine("/srv/devices", serial);
            return File.ReadAllText(full);
        }
    }
}

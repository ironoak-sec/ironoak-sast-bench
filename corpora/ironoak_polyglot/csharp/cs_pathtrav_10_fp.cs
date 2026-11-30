using System;
using System.IO;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10FilesSafe
    {
        public string ReadDoc(string serial)
        {
            var root = Path.GetFullPath("/srv/devices");
            var safe = Path.GetFileName(serial);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

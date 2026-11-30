using System;
using System.IO;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5FilesSafe
    {
        public string ReadDoc(string track)
        {
            var root = Path.GetFullPath("/srv/shipments");
            var safe = Path.GetFileName(track);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

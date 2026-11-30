using System;
using System.IO;

namespace Ironoak.Polyglot.Reports
{
    public class ReportsController6FilesSafe
    {
        public string ReadDoc(string slug)
        {
            var root = Path.GetFullPath("/srv/reports");
            var safe = Path.GetFileName(slug);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

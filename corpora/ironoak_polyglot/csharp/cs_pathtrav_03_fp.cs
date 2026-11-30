using System;
using System.IO;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3FilesSafe
    {
        public string ReadDoc(string inv)
        {
            var root = Path.GetFullPath("/srv/invoices");
            var safe = Path.GetFileName(inv);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

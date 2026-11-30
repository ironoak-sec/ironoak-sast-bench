using System;
using System.IO;

namespace Ironoak.Polyglot.Tickets
{
    public class TicketsController4FilesSafe
    {
        public string ReadDoc(string ticket)
        {
            var root = Path.GetFullPath("/srv/tickets");
            var safe = Path.GetFileName(ticket);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

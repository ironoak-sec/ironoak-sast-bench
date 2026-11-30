using System;
using System.IO;

namespace Ironoak.Polyglot.Sessions
{
    public class SessionsController8FilesSafe
    {
        public string ReadDoc(string sid)
        {
            var root = Path.GetFullPath("/srv/sessions");
            var safe = Path.GetFileName(sid);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

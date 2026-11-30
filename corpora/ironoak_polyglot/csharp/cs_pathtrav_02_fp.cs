using System;
using System.IO;

namespace Ironoak.Polyglot.Users
{
    public class UsersController2FilesSafe
    {
        public string ReadDoc(string user)
        {
            var root = Path.GetFullPath("/srv/users");
            var safe = Path.GetFileName(user);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

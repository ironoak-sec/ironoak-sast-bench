using System;
using System.IO;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9FilesSafe
    {
        public string ReadDoc(string hook)
        {
            var root = Path.GetFullPath("/srv/webhooks");
            var safe = Path.GetFileName(hook);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

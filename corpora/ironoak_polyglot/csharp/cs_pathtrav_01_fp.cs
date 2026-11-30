using System;
using System.IO;

namespace Ironoak.Polyglot.Orders
{
    public class OrdersController1FilesSafe
    {
        public string ReadDoc(string code)
        {
            var root = Path.GetFullPath("/srv/orders");
            var safe = Path.GetFileName(code);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

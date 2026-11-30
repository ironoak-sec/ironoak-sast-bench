using System;
using System.IO;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7FilesSafe
    {
        public string ReadDoc(string sku)
        {
            var root = Path.GetFullPath("/srv/catalog");
            var safe = Path.GetFileName(sku);
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }
    }
}

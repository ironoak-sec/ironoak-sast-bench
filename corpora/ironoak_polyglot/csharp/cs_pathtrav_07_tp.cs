using System.IO;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7Files
    {
        public string ReadDoc(string sku)
        {
            var full = Path.Combine("/srv/catalog", sku);
            return File.ReadAllText(full);
        }
    }
}

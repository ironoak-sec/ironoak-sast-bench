using System.Diagnostics;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7Diag
    {
        public void RunCheck(string sku)
        {
            Process.Start("cmd.exe", "/c nslookup " + sku);
        }
    }
}

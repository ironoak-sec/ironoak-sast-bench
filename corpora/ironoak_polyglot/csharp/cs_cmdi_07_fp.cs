using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7DiagSafe
    {
        public void RunCheck(string sku)
        {
            if (!Regex.IsMatch(sku, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(sku);
            Process.Start(psi);
        }
    }
}

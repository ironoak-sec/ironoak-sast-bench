using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3DiagSafe
    {
        public void RunCheck(string inv)
        {
            if (!Regex.IsMatch(inv, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(inv);
            Process.Start(psi);
        }
    }
}

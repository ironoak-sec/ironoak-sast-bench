using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Orders
{
    public class OrdersController1DiagSafe
    {
        public void RunCheck(string code)
        {
            if (!Regex.IsMatch(code, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(code);
            Process.Start(psi);
        }
    }
}

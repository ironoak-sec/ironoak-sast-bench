using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Reports
{
    public class ReportsController6DiagSafe
    {
        public void RunCheck(string slug)
        {
            if (!Regex.IsMatch(slug, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(slug);
            Process.Start(psi);
        }
    }
}

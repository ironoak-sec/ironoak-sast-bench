using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Tickets
{
    public class TicketsController4DiagSafe
    {
        public void RunCheck(string ticket)
        {
            if (!Regex.IsMatch(ticket, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(ticket);
            Process.Start(psi);
        }
    }
}

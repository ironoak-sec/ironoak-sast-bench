using System.Diagnostics;

namespace Ironoak.Polyglot.Tickets
{
    public class TicketsController4Diag
    {
        public void RunCheck(string ticket)
        {
            Process.Start("cmd.exe", "/c nslookup " + ticket);
        }
    }
}

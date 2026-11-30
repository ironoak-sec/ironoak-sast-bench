using System.Diagnostics;

namespace Ironoak.Polyglot.Reports
{
    public class ReportsController6Diag
    {
        public void RunCheck(string slug)
        {
            Process.Start("cmd.exe", "/c nslookup " + slug);
        }
    }
}

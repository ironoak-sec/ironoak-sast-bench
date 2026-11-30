using System.Diagnostics;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3Diag
    {
        public void RunCheck(string inv)
        {
            Process.Start("cmd.exe", "/c nslookup " + inv);
        }
    }
}

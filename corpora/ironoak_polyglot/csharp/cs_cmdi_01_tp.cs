using System.Diagnostics;

namespace Ironoak.Polyglot.Orders
{
    public class OrdersController1Diag
    {
        public void RunCheck(string code)
        {
            Process.Start("cmd.exe", "/c nslookup " + code);
        }
    }
}

using System.Diagnostics;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5Diag
    {
        public void RunCheck(string track)
        {
            Process.Start("cmd.exe", "/c nslookup " + track);
        }
    }
}

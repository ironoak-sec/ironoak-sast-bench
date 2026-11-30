using System.Diagnostics;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10Diag
    {
        public void RunCheck(string serial)
        {
            Process.Start("cmd.exe", "/c nslookup " + serial);
        }
    }
}

using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10DiagSafe
    {
        public void RunCheck(string serial)
        {
            if (!Regex.IsMatch(serial, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(serial);
            Process.Start(psi);
        }
    }
}

using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5DiagSafe
    {
        public void RunCheck(string track)
        {
            if (!Regex.IsMatch(track, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(track);
            Process.Start(psi);
        }
    }
}

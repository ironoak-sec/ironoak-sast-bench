using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Sessions
{
    public class SessionsController8DiagSafe
    {
        public void RunCheck(string sid)
        {
            if (!Regex.IsMatch(sid, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(sid);
            Process.Start(psi);
        }
    }
}

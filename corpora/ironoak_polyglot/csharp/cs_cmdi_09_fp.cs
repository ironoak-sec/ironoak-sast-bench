using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9DiagSafe
    {
        public void RunCheck(string hook)
        {
            if (!Regex.IsMatch(hook, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(hook);
            Process.Start(psi);
        }
    }
}

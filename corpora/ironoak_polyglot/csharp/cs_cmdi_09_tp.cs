using System.Diagnostics;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9Diag
    {
        public void RunCheck(string hook)
        {
            Process.Start("cmd.exe", "/c nslookup " + hook);
        }
    }
}

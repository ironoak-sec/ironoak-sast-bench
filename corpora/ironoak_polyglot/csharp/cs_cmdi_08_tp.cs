using System.Diagnostics;

namespace Ironoak.Polyglot.Sessions
{
    public class SessionsController8Diag
    {
        public void RunCheck(string sid)
        {
            Process.Start("cmd.exe", "/c nslookup " + sid);
        }
    }
}

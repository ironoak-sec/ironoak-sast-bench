using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.Users
{
    public class UsersController2DiagSafe
    {
        public void RunCheck(string user)
        {
            if (!Regex.IsMatch(user, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {
                UseShellExecute = false
            };
            psi.ArgumentList.Add(user);
            Process.Start(psi);
        }
    }
}

using System.Diagnostics;

namespace Ironoak.Polyglot.Users
{
    public class UsersController2Diag
    {
        public void RunCheck(string user)
        {
            Process.Start("cmd.exe", "/c nslookup " + user);
        }
    }
}

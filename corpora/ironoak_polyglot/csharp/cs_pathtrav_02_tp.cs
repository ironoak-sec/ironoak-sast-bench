using System.IO;

namespace Ironoak.Polyglot.Users
{
    public class UsersController2Files
    {
        public string ReadDoc(string user)
        {
            var full = Path.Combine("/srv/users", user);
            return File.ReadAllText(full);
        }
    }
}

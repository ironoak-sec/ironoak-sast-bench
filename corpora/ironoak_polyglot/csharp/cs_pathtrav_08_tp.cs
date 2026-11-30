using System.IO;

namespace Ironoak.Polyglot.Sessions
{
    public class SessionsController8Files
    {
        public string ReadDoc(string sid)
        {
            var full = Path.Combine("/srv/sessions", sid);
            return File.ReadAllText(full);
        }
    }
}

using System.IO;

namespace Ironoak.Polyglot.Tickets
{
    public class TicketsController4Files
    {
        public string ReadDoc(string ticket)
        {
            var full = Path.Combine("/srv/tickets", ticket);
            return File.ReadAllText(full);
        }
    }
}

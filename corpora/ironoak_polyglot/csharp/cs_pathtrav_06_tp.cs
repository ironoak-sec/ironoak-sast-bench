using System.IO;

namespace Ironoak.Polyglot.Reports
{
    public class ReportsController6Files
    {
        public string ReadDoc(string slug)
        {
            var full = Path.Combine("/srv/reports", slug);
            return File.ReadAllText(full);
        }
    }
}

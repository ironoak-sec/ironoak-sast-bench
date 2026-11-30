using System.IO;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3Files
    {
        public string ReadDoc(string inv)
        {
            var full = Path.Combine("/srv/invoices", inv);
            return File.ReadAllText(full);
        }
    }
}

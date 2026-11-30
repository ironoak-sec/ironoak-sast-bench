using System.IO;

namespace Ironoak.Polyglot.Orders
{
    public class OrdersController1Files
    {
        public string ReadDoc(string code)
        {
            var full = Path.Combine("/srv/orders", code);
            return File.ReadAllText(full);
        }
    }
}

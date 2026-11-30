using System.IO;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5Files
    {
        public string ReadDoc(string track)
        {
            var full = Path.Combine("/srv/shipments", track);
            return File.ReadAllText(full);
        }
    }
}

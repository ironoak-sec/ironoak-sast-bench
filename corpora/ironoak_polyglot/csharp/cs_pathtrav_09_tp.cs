using System.IO;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9Files
    {
        public string ReadDoc(string hook)
        {
            var full = Path.Combine("/srv/webhooks", hook);
            return File.ReadAllText(full);
        }
    }
}

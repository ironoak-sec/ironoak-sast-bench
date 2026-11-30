using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9CryptoSafe
    {
        public byte[] HashToken(string secret)
        {
            return SHA256.HashData(Encoding.UTF8.GetBytes(secret));
        }
    }
}

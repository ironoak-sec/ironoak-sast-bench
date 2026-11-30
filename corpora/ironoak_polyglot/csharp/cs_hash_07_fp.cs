using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7CryptoSafe
    {
        public byte[] HashToken(string secret)
        {
            return SHA256.HashData(Encoding.UTF8.GetBytes(secret));
        }
    }
}

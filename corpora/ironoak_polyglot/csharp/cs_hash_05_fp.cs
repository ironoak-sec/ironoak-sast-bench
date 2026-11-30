using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5CryptoSafe
    {
        public byte[] HashToken(string secret)
        {
            return SHA256.HashData(Encoding.UTF8.GetBytes(secret));
        }
    }
}

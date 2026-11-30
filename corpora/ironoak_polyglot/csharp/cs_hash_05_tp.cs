using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5Crypto
    {
        public byte[] HashToken(string secret)
        {
            using var md5 = MD5.Create();
            return md5.ComputeHash(Encoding.UTF8.GetBytes(secret));
        }
    }
}

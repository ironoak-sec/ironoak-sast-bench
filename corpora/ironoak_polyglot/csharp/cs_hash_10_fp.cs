using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10CryptoSafe
    {
        public byte[] HashToken(string secret)
        {
            return SHA256.HashData(Encoding.UTF8.GetBytes(secret));
        }
    }
}

using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3Crypto
    {
        public byte[] HashToken(string secret)
        {
            using var md5 = MD5.Create();
            return md5.ComputeHash(Encoding.UTF8.GetBytes(secret));
        }
    }
}

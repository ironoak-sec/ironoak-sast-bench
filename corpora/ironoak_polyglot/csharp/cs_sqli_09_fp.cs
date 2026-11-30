using System.Data.SqlClient;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string hook)
        {
            var cmd = new SqlCommand("SELECT * FROM webhook_logs WHERE hook_name = @val", conn);
            cmd.Parameters.AddWithValue("@val", hook);
            return cmd.ExecuteReader();
        }
    }
}

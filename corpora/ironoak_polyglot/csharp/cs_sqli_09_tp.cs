using System.Data.SqlClient;

namespace Ironoak.Polyglot.Webhooks
{
    public class WebhooksController9
    {
        public SqlDataReader Lookup(SqlConnection conn, string hook)
        {
            var sql = "SELECT * FROM webhook_logs WHERE hook_name = '" + hook + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

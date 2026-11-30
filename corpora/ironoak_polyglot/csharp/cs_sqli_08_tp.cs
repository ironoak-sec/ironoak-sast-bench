using System.Data.SqlClient;

namespace Ironoak.Polyglot.Sessions
{
    public class SessionsController8
    {
        public SqlDataReader Lookup(SqlConnection conn, string sid)
        {
            var sql = "SELECT * FROM user_sessions WHERE session_tag = '" + sid + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

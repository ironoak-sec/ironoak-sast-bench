using System.Data.SqlClient;

namespace Ironoak.Polyglot.Sessions
{
    public class SessionsController8Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string sid)
        {
            var cmd = new SqlCommand("SELECT * FROM user_sessions WHERE session_tag = @val", conn);
            cmd.Parameters.AddWithValue("@val", sid);
            return cmd.ExecuteReader();
        }
    }
}

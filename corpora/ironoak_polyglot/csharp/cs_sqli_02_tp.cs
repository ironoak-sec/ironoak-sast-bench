using System.Data.SqlClient;

namespace Ironoak.Polyglot.Users
{
    public class UsersController2
    {
        public SqlDataReader Lookup(SqlConnection conn, string user)
        {
            var sql = "SELECT * FROM accounts WHERE username = '" + user + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

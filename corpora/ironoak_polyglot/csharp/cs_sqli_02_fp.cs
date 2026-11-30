using System.Data.SqlClient;

namespace Ironoak.Polyglot.Users
{
    public class UsersController2Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string user)
        {
            var cmd = new SqlCommand("SELECT * FROM accounts WHERE username = @val", conn);
            cmd.Parameters.AddWithValue("@val", user);
            return cmd.ExecuteReader();
        }
    }
}

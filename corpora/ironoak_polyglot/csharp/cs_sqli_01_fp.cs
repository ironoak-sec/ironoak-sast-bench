using System.Data.SqlClient;

namespace Ironoak.Polyglot.Orders
{
    public class OrdersController1Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string code)
        {
            var cmd = new SqlCommand("SELECT * FROM orders WHERE order_code = @val", conn);
            cmd.Parameters.AddWithValue("@val", code);
            return cmd.ExecuteReader();
        }
    }
}

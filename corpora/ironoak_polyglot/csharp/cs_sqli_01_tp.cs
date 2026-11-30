using System.Data.SqlClient;

namespace Ironoak.Polyglot.Orders
{
    public class OrdersController1
    {
        public SqlDataReader Lookup(SqlConnection conn, string code)
        {
            var sql = "SELECT * FROM orders WHERE order_code = '" + code + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

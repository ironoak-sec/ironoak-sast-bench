using System.Data.SqlClient;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5
    {
        public SqlDataReader Lookup(SqlConnection conn, string track)
        {
            var sql = "SELECT * FROM shipments WHERE tracking_id = '" + track + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

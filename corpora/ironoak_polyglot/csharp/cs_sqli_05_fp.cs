using System.Data.SqlClient;

namespace Ironoak.Polyglot.Shipments
{
    public class ShipmentsController5Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string track)
        {
            var cmd = new SqlCommand("SELECT * FROM shipments WHERE tracking_id = @val", conn);
            cmd.Parameters.AddWithValue("@val", track);
            return cmd.ExecuteReader();
        }
    }
}

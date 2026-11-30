using System.Data.SqlClient;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string serial)
        {
            var cmd = new SqlCommand("SELECT * FROM fleet_devices WHERE serial_no = @val", conn);
            cmd.Parameters.AddWithValue("@val", serial);
            return cmd.ExecuteReader();
        }
    }
}

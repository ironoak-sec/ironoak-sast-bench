using System.Data.SqlClient;

namespace Ironoak.Polyglot.Devices
{
    public class DevicesController10
    {
        public SqlDataReader Lookup(SqlConnection conn, string serial)
        {
            var sql = "SELECT * FROM fleet_devices WHERE serial_no = '" + serial + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

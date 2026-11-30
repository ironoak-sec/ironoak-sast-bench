using System.Data.SqlClient;

namespace Ironoak.Polyglot.Reports
{
    public class ReportsController6
    {
        public SqlDataReader Lookup(SqlConnection conn, string slug)
        {
            var sql = "SELECT * FROM audit_reports WHERE report_slug = '" + slug + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

using System.Data.SqlClient;

namespace Ironoak.Polyglot.Reports
{
    public class ReportsController6Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string slug)
        {
            var cmd = new SqlCommand("SELECT * FROM audit_reports WHERE report_slug = @val", conn);
            cmd.Parameters.AddWithValue("@val", slug);
            return cmd.ExecuteReader();
        }
    }
}

using System.Data.SqlClient;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3
    {
        public SqlDataReader Lookup(SqlConnection conn, string inv)
        {
            var sql = "SELECT * FROM invoices WHERE invoice_no = '" + inv + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

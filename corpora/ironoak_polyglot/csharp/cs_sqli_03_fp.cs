using System.Data.SqlClient;

namespace Ironoak.Polyglot.Invoices
{
    public class InvoicesController3Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string inv)
        {
            var cmd = new SqlCommand("SELECT * FROM invoices WHERE invoice_no = @val", conn);
            cmd.Parameters.AddWithValue("@val", inv);
            return cmd.ExecuteReader();
        }
    }
}

using System.Data.SqlClient;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string sku)
        {
            var cmd = new SqlCommand("SELECT * FROM products WHERE sku_code = @val", conn);
            cmd.Parameters.AddWithValue("@val", sku);
            return cmd.ExecuteReader();
        }
    }
}

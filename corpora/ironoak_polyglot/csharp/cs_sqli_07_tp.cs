using System.Data.SqlClient;

namespace Ironoak.Polyglot.Catalog
{
    public class CatalogController7
    {
        public SqlDataReader Lookup(SqlConnection conn, string sku)
        {
            var sql = "SELECT * FROM products WHERE sku_code = '" + sku + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

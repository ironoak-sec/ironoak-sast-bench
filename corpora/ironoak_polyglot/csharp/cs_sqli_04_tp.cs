using System.Data.SqlClient;

namespace Ironoak.Polyglot.Tickets
{
    public class TicketsController4
    {
        public SqlDataReader Lookup(SqlConnection conn, string ticket)
        {
            var sql = "SELECT * FROM support_tickets WHERE ticket_key = '" + ticket + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }
    }
}

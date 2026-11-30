using System.Data.SqlClient;

namespace Ironoak.Polyglot.Tickets
{
    public class TicketsController4Safe
    {
        public SqlDataReader Lookup(SqlConnection conn, string ticket)
        {
            var cmd = new SqlCommand("SELECT * FROM support_tickets WHERE ticket_key = @val", conn);
            cmd.Parameters.AddWithValue("@val", ticket);
            return cmd.ExecuteReader();
        }
    }
}

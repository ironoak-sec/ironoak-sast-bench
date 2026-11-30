using System.Data.SqlClient;

public class OrderRepo {
    public void Find(SqlConnection conn, string userId) {
        var cmd = new SqlCommand("SELECT * FROM Orders WHERE UserId = @uid", conn);
        cmd.Parameters.AddWithValue("@uid", userId);
        cmd.ExecuteReader();
    }
}

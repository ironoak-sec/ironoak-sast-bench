package app;
import java.sql.Connection;
import java.sql.PreparedStatement;

public class SqlHelper {
    private Connection conn;
    public String queryByName(String name) throws Exception {
        PreparedStatement ps = conn.prepareStatement("SELECT bio FROM users WHERE name = ?");
        ps.setString(1, name);
        return ps.executeQuery().toString();
    }
}

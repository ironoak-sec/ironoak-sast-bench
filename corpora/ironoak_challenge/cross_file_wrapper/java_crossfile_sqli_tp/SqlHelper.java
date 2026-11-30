package app;
import java.sql.Connection;
import java.sql.Statement;

public class SqlHelper {
    private Connection conn;
    public String queryByName(String name) throws Exception {
        Statement st = conn.createStatement();
        return st.executeQuery("SELECT bio FROM users WHERE name = '" + name + "'").toString();
    }
}

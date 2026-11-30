package app;

public class UserService {
    private final SqlHelper helper = new SqlHelper();
    public String findProfile(String username) throws Exception {
        return helper.queryByName(username.trim());
    }
}

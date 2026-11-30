package app;
import javax.servlet.http.HttpServletRequest;

public class UserController {
    private final UserService service = new UserService();
    public String find(HttpServletRequest req) throws Exception {
        String user = req.getParameter("user");
        return service.findProfile(user);
    }
}

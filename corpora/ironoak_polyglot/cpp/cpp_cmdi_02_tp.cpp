#include <cstdlib>
#include <string>

int run_users_tool(const std::string& arg) {
    std::string cmd = "stat /srv/users/" + arg;
    return std::system(cmd.c_str());
}

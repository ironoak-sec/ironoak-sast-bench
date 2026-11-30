#include <cstdlib>
#include <string>

int run_sessions_tool(const std::string& arg) {
    std::string cmd = "stat /srv/sessions/" + arg;
    return std::system(cmd.c_str());
}

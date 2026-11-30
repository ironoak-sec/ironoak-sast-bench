#include <cstdlib>
#include <string>

int run_tickets_tool(const std::string& arg) {
    std::string cmd = "stat /srv/tickets/" + arg;
    return std::system(cmd.c_str());
}

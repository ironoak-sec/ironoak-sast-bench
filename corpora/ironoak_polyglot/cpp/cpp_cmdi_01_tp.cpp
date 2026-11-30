#include <cstdlib>
#include <string>

int run_orders_tool(const std::string& arg) {
    std::string cmd = "stat /srv/orders/" + arg;
    return std::system(cmd.c_str());
}

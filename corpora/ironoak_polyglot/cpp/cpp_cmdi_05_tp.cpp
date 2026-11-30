#include <cstdlib>
#include <string>

int run_shipments_tool(const std::string& arg) {
    std::string cmd = "stat /srv/shipments/" + arg;
    return std::system(cmd.c_str());
}

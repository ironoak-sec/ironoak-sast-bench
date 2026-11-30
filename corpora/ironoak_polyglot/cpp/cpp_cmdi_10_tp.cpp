#include <cstdlib>
#include <string>

int run_devices_tool(const std::string& arg) {
    std::string cmd = "stat /srv/devices/" + arg;
    return std::system(cmd.c_str());
}

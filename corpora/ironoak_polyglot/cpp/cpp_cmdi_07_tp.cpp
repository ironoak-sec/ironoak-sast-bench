#include <cstdlib>
#include <string>

int run_catalog_tool(const std::string& arg) {
    std::string cmd = "stat /srv/catalog/" + arg;
    return std::system(cmd.c_str());
}

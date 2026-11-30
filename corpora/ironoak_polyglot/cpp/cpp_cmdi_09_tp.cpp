#include <cstdlib>
#include <string>

int run_webhooks_tool(const std::string& arg) {
    std::string cmd = "stat /srv/webhooks/" + arg;
    return std::system(cmd.c_str());
}

#include <cstdlib>
#include <string>

int run_reports_tool(const std::string& arg) {
    std::string cmd = "stat /srv/reports/" + arg;
    return std::system(cmd.c_str());
}

#include <cstdlib>
#include <string>

int run_invoices_tool(const std::string& arg) {
    std::string cmd = "stat /srv/invoices/" + arg;
    return std::system(cmd.c_str());
}

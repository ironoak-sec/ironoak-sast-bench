#include <string>
#include <filesystem>

bool run_orders_tool_safe(const std::string& arg) {
    if (arg.find("..") != std::string::npos || arg.find('/') != std::string::npos) {
        return false;
    }
    std::filesystem::path p = std::filesystem::path("/srv/orders") / arg;
    return std::filesystem::exists(p);
}

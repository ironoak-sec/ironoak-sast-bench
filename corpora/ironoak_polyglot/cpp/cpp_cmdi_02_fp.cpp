#include <string>
#include <filesystem>

bool run_users_tool_safe(const std::string& arg) {
    if (arg.find("..") != std::string::npos || arg.find('/') != std::string::npos) {
        return false;
    }
    std::filesystem::path p = std::filesystem::path("/srv/users") / arg;
    return std::filesystem::exists(p);
}

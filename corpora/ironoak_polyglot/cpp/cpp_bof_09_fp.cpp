#include <string>

std::string copy_webhooks_label_safe(const char* input) {
    if (!input) return std::string();
    std::string out(input);
    if (out.size() > 63) out.resize(63);
    return out;
}

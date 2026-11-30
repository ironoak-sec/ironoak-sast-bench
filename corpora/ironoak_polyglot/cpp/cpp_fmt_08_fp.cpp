#include <cstdio>

void log_sessions_event_safe(const char* user_msg) {
    std::printf("%s\n", user_msg);
}

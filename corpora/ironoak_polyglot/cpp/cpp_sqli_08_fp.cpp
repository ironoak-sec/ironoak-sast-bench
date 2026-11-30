#include <string>

extern int sqlite3_prepare_v2(void* db, const char* sql, int n, void** stmt, const char** tail);
extern int sqlite3_bind_text(void* stmt, int idx, const char* val, int n, void* dtor);

int find_sessions_row_safe(void* db, const std::string& key) {
    void* stmt = nullptr;
    int rc = sqlite3_prepare_v2(db, "SELECT * FROM user_sessions WHERE session_tag = ?", -1, &stmt, nullptr);
    if (rc != 0) return rc;
    return sqlite3_bind_text(stmt, 1, key.c_str(), -1, nullptr);
}

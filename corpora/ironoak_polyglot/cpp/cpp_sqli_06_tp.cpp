#include <string>

extern int sqlite3_exec(void* db, const char* sql, void* cb, void* arg, char** err);

int find_reports_row(void* db, const std::string& key) {
    std::string sql = "SELECT * FROM audit_reports WHERE report_slug = '" + key + "'";
    return sqlite3_exec(db, sql.c_str(), nullptr, nullptr, nullptr);
}

#include <string>

extern int sqlite3_exec(void* db, const char* sql, void* cb, void* arg, char** err);

int find_shipments_row(void* db, const std::string& key) {
    std::string sql = "SELECT * FROM shipments WHERE tracking_id = '" + key + "'";
    return sqlite3_exec(db, sql.c_str(), nullptr, nullptr, nullptr);
}

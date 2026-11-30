#include <string>

extern int sqlite3_exec(void* db, const char* sql, void* cb, void* arg, char** err);

int find_catalog_row(void* db, const std::string& key) {
    std::string sql = "SELECT * FROM products WHERE sku_code = '" + key + "'";
    return sqlite3_exec(db, sql.c_str(), nullptr, nullptr, nullptr);
}

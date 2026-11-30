import Foundation
import SQLite3

final class OrderLookupSafeStore {
    func findOrders(db: OpaquePointer?, customerCode: String) -> Int32 {
        let query = "SELECT id, amount FROM orders WHERE customer_code = ?"
        var stmt: OpaquePointer?
        guard sqlite3_prepare_v2(db, query, -1, &stmt, nil) == SQLITE_OK else {
            return SQLITE_ERROR
        }
        defer { sqlite3_finalize(stmt) }
        sqlite3_bind_text(stmt, 1, customerCode, -1, nil)
        return sqlite3_step(stmt)
    }
}

import Foundation
import SQLite3

struct InvoiceSafePurger {
    func purge(db: OpaquePointer?, invoiceId: Int64) -> Int32 {
        var stmt: OpaquePointer?
        let sql = "DELETE FROM invoices WHERE id = ?"
        guard sqlite3_prepare_v2(db, sql, -1, &stmt, nil) == SQLITE_OK else {
            return SQLITE_ERROR
        }
        defer { sqlite3_finalize(stmt) }
        sqlite3_bind_int64(stmt, 1, invoiceId)
        return sqlite3_step(stmt)
    }
}

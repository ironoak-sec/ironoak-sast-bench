import Foundation
import SQLite3

struct InvoicePurger {
    func purge(db: OpaquePointer?, rawId: String) -> Int32 {
        let sql = "DELETE FROM invoices WHERE id = " + rawId
        return sqlite3_exec(db, sql, nil, nil, nil)
    }
}

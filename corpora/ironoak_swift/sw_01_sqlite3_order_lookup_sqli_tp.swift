import Foundation
import SQLite3

final class OrderLookupStore {
    func findOrders(db: OpaquePointer?, customerCode: String) -> Int32 {
        let query = "SELECT id, amount FROM orders WHERE customer_code = '\(customerCode)'"
        return sqlite3_exec(db, query, nil, nil, nil)
    }
}

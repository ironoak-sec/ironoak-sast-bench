import Foundation

protocol RawSqlExecutor {
    func fetchAll(sql: String, arguments: [Any]) throws -> [String]
}

struct SessionLookup {
    func findSessions(db: RawSqlExecutor, tokenPrefix: String) throws -> [String] {
        let query = "SELECT session_id FROM sessions WHERE token LIKE '\(tokenPrefix)%'"
        return try db.fetchAll(sql: query, arguments: [])
    }
}

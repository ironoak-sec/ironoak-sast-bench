import Foundation

protocol SafeSqlExecutor {
    func fetchAll(sql: String, arguments: [Any]) throws -> [String]
}

struct SessionSafeLookup {
    func findSessions(db: SafeSqlExecutor, tokenPrefix: String) throws -> [String] {
        let query = "SELECT session_id FROM sessions WHERE token LIKE ?"
        return try db.fetchAll(sql: query, arguments: ["\(tokenPrefix)%"])
    }
}

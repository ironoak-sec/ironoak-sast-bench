import Vapor
import SQLKit

struct AccountSearchSafeController {
    func search(req: Request, sql: SQLDatabase) async throws -> [SQLRow] {
        let email = try req.query.get(String.self, at: "email")
        return try await sql.raw("SELECT id, role FROM accounts WHERE email = \(bind: email)").all()
    }
}

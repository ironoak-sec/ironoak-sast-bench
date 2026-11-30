import Vapor
import SQLKit

struct AccountSearchController {
    func search(req: Request, sql: SQLDatabase) async throws -> [SQLRow] {
        let email = try req.query.get(String.self, at: "email")
        return try await sql.raw("SELECT id, role FROM accounts WHERE email = '\(unsafeRaw: email)'").all()
    }
}

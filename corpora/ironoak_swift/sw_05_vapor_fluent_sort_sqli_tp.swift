import Vapor
import SQLKit

struct AuditFeedRoute {
    func listEvents(req: Request, db: SQLDatabase) async throws -> [SQLRow] {
        let sortCol = try req.query.get(String.self, at: "sort")
        return try await db.raw("SELECT id, action FROM audit_logs ORDER BY \(unsafeRaw: sortCol) DESC").all()
    }
}

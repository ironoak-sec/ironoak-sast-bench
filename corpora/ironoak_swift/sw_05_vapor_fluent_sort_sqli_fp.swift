import Vapor
import SQLKit

struct AuditFeedSafeRoute {
    private let allowedColumns: [String: String] = [
        "time": "created_at",
        "action": "action",
        "actor": "actor_id"
    ]

    func listEvents(req: Request, db: SQLDatabase) async throws -> [SQLRow] {
        let key = (try? req.query.get(String.self, at: "sort")) ?? "time"
        let col = allowedColumns[key] ?? "created_at"
        return try await db.raw("SELECT id, action FROM audit_logs ORDER BY \(unsafeRaw: col) DESC").all()
    }
}

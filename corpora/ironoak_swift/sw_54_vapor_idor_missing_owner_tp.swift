import Vapor

protocol DocumentRepo {
    func find(id: UUID) async throws -> String?
}

struct DocumentApiRoute {
    func getDoc(req: Request, repo: DocumentRepo) async throws -> String {
        guard let docId = req.parameters.get("id", as: UUID.self) else {
            throw Abort(.badRequest)
        }
        guard let body = try await repo.find(id: docId) else {
            throw Abort(.notFound)
        }
        return body
    }
}

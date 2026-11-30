import Vapor

protocol ScopedDocumentRepo {
    func find(id: UUID, ownerId: UUID) async throws -> String?
}

struct DocumentApiSafeRoute {
    func getDoc(req: Request, ownerId: UUID, repo: ScopedDocumentRepo) async throws -> String {
        guard let docId = req.parameters.get("id", as: UUID.self) else {
            throw Abort(.badRequest)
        }
        guard let body = try await repo.find(id: docId, ownerId: ownerId) else {
            throw Abort(.forbidden)
        }
        return body
    }
}

import Vapor

struct WebhookTester {
    func probe(req: Request) async throws -> ClientResponse {
        let target = try req.query.get(String.self, at: "endpoint")
        return try await req.client.get(URI(string: target))
    }
}

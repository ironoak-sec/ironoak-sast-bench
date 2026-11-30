import Vapor

struct OidcConfigSafeProxy {
    private let issuers: [String: String] = [
        "apple": "https://appleid.apple.com/.well-known/openid-configuration",
        "google": "https://accounts.google.com/.well-known/openid-configuration"
    ]

    func discover(req: Request) async throws -> ClientResponse {
        let provider = try req.query.get(String.self, at: "provider")
        guard let endpoint = issuers[provider] else {
            throw Abort(.badRequest)
        }
        return try await req.client.get(URI(string: endpoint))
    }
}

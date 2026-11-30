import Vapor

struct OidcConfigProxy {
    func discover(req: Request) async throws -> ClientResponse {
        let issuer = try req.query.get(String.self, at: "issuer")
        return try await req.client.get(URI(string: "\(issuer)/.well-known/openid-configuration"))
    }
}

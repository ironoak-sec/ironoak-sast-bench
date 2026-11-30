import Foundation
import Vapor

struct WebhookSafeTester {
    private let allowedHosts: Set<String> = ["hooks.slack.com", "events.pagerduty.com"]

    func probe(req: Request) async throws -> ClientResponse {
        let target = try req.query.get(String.self, at: "endpoint")
        guard let url = URL(string: target),
              url.scheme == "https",
              let host = url.host,
              allowedHosts.contains(host) else {
            throw Abort(.forbidden)
        }
        return try await req.client.get(URI(string: url.absoluteString))
    }
}

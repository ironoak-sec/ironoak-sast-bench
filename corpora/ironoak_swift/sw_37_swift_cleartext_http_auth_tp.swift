import Foundation

struct ApiSyncClient {
    func pushMetrics(token: String, body: Data) async throws {
        var req = URLRequest(url: URL(string: "http://api.example.com/v1/metrics")!)
        req.httpMethod = "POST"
        req.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        req.httpBody = body
        _ = try await URLSession.shared.data(for: req)
    }
}

import Foundation

final class PreviewSafeFetcher {
    private let allowedHosts: Set<String> = ["cdn.example.com", "images.example.com"]

    func fetchRemote(urlString: String) async throws -> Data {
        guard let url = URL(string: urlString),
              url.scheme == "https",
              let host = url.host,
              allowedHosts.contains(host) else {
            throw URLError(.unsupportedURL)
        }
        let (data, _) = try await URLSession.shared.data(from: url)
        return data
    }
}

import Foundation

struct AvatarDownloader {
    func load(avatarURL: String) throws -> Data {
        guard let url = URL(string: avatarURL) else {
            throw URLError(.badURL)
        }
        return try Data(contentsOf: url)
    }
}

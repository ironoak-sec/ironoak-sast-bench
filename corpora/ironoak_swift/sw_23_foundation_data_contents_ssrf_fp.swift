import Foundation

struct AvatarSafeDownloader {
    func load(assetId: UUID) throws -> Data {
        let fixedURL = URL(string: "https://static.example.com/avatars/\(assetId.uuidString).png")!
        return try Data(contentsOf: fixedURL)
    }
}

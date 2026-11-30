import Foundation

struct SavedSession: Codable {
    let userId: String
    let role: String
}

final class StateSafeArchiver {
    func restoreState(from untrustedData: Data) throws -> SavedSession {
        return try JSONDecoder().decode(SavedSession.self, from: untrustedData)
    }
}

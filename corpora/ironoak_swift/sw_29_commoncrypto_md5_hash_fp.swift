import Foundation
import CryptoKit

struct ModernPasswordHasher {
    func hash(password: String, salt: Data) -> Data {
        var combined = salt
        combined.append(Data(password.utf8))
        return Data(SHA256.hash(data: combined))
    }
}

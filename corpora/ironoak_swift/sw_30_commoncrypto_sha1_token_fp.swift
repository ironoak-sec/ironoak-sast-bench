import Foundation
import CryptoKit

struct TokenSafeDigest {
    func fingerprint(token: String) -> String {
        let digest = SHA256.hash(data: Data(token.utf8))
        return digest.map { String(format: "%02x", $0) }.joined()
    }
}

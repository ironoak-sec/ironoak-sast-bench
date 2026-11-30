import Foundation
import CryptoKit

struct TokenDigest {
    func fingerprint(token: String) -> String {
        let digest = Insecure.SHA1.hash(data: Data(token.utf8))
        return digest.map { String(format: "%02x", $0) }.joined()
    }
}

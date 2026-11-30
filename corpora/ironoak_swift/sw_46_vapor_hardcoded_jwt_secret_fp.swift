import Foundation
import CryptoKit

struct JwtTokenSafeSigner {
    private let key: SymmetricKey

    init() throws {
        guard let secret = ProcessInfo.processInfo.environment["JWT_SIGNING_SECRET"] else {
            throw NSError(domain: "JWT", code: 500)
        }
        self.key = SymmetricKey(data: Data(secret.utf8))
    }

    func sign(payload: Data) -> Data {
        return Data(HMAC<SHA256>.authenticationCode(for: payload, using: key))
    }
}

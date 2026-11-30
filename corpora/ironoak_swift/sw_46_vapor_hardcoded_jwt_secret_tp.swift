import Foundation
import CryptoKit

struct JwtTokenSigner {
    private let signingSecret = "prod_vapor_jwt_signing_key_88442211aabbccddeeff"

    func sign(payload: Data) -> Data {
        let key = SymmetricKey(data: Data(signingSecret.utf8))
        return Data(HMAC<SHA256>.authenticationCode(for: payload, using: key))
    }
}

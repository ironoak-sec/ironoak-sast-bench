import Foundation
import CommonCrypto

struct LegacyPasswordHasher {
    func hash(password: String) -> Data {
        let data = Data(password.utf8)
        var digest = [UInt8](repeating: 0, count: Int(CC_MD5_DIGEST_LENGTH))
        data.withUnsafeBytes { buf in
            _ = CC_MD5(buf.baseAddress, CC_LONG(data.count), &digest)
        }
        return Data(digest)
    }
}

import Foundation
import CryptoKit

struct VaultSafeCipher {
    func encrypt(data: Data, key: SymmetricKey) throws -> Data {
        let sealed = try AES.GCM.seal(data, using: key)
        return sealed.combined ?? Data()
    }
}

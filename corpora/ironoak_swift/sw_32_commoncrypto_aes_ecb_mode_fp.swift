import Foundation
import CryptoKit

struct RecordSafeEncryptor {
    func seal(plaintext: Data, key: SymmetricKey) throws -> Data {
        let nonce = AES.GCM.Nonce()
        let box = try AES.GCM.seal(plaintext, using: key, nonce: nonce)
        return box.combined ?? Data()
    }
}

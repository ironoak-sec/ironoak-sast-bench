import Foundation
import CommonCrypto

struct RecordEncryptor {
    func seal(plaintext: Data, key: Data) -> Data {
        var outLen = 0
        var outBuf = [UInt8](repeating: 0, count: plaintext.count + kCCBlockSizeAES128)
        _ = plaintext.withUnsafeBytes { pt in
            key.withUnsafeBytes { k in
                CCCrypt(
                    CCOperation(kCCEncrypt),
                    CCAlgorithm(kCCAlgorithmAES),
                    CCOptions(kCCOptionECBMode | kCCOptionPKCS7Padding),
                    k.baseAddress, key.count,
                    nil,
                    pt.baseAddress, plaintext.count,
                    &outBuf, outBuf.count,
                    &outLen
                )
            }
        }
        return Data(bytes: outBuf, count: outLen)
    }
}

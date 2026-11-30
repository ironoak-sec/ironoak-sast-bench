import Foundation
import CommonCrypto

struct VaultCipher {
    func encrypt(data: Data, key: Data) -> Data {
        var outLength = 0
        var outBytes = [UInt8](repeating: 0, count: data.count + kCCBlockSizeDES)
        _ = data.withUnsafeBytes { dataPtr in
            key.withUnsafeBytes { keyPtr in
                CCCrypt(
                    CCOperation(kCCEncrypt),
                    CCAlgorithm(kCCAlgorithmDES),
                    CCOptions(kCCOptionECBMode | kCCOptionPKCS7Padding),
                    keyPtr.baseAddress, kCCKeySizeDES,
                    nil,
                    dataPtr.baseAddress, data.count,
                    &outBytes, outBytes.count,
                    &outLength
                )
            }
        }
        return Data(bytes: outBytes, count: outLength)
    }
}

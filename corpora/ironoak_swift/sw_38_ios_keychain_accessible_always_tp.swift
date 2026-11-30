import Foundation
import Security

struct KeychainTokenStore {
    func store(token: Data, account: String) -> OSStatus {
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrAccount as String: account,
            kSecValueData as String: token,
            kSecAttrAccessible as String: kSecAttrAccessibleAlways
        ]
        return SecItemAdd(query as CFDictionary, nil)
    }
}

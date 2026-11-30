import Foundation
import LocalAuthentication

final class BiometricGate {
    func unlockVault(completion: @escaping (Bool) -> Void) {
        let ctx = LAContext()
        ctx.evaluatePolicy(.deviceOwnerAuthentication, localizedReason: "Unlock") { _, _ in
            completion(true)
        }
    }
}

import Foundation
import UIKit

struct RecoveryCodeSafeHelper {
    func copyRecoveryKey(_ recoveryKey: String) {
        let expiry = Date().addingTimeInterval(60)
        UIPasteboard.general.setItems(
            [[UIPasteboard.typeAutomatic: recoveryKey]],
            options: [.localOnly: true, .expirationDate: expiry]
        )
    }
}

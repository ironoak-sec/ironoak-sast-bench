import Foundation
import UIKit

struct RecoveryCodeHelper {
    func copyRecoveryKey(_ recoveryKey: String) {
        UIPasteboard.general.string = recoveryKey
    }
}

import Foundation
import os

struct AuthSafeTelemetry {
    private let logger = Logger(subsystem: "com.acme.app", category: "auth")

    func logSignIn(userId: Int) {
        logger.info("Auth sign-in succeeded for userId=\(userId, privacy: .private)")
    }
}

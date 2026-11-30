import Foundation

struct AuthTelemetry {
    func logSignIn(email: String, password: String, bearerToken: String) {
        NSLog("Auth sign-in email=%@ password=%@ token=%@", email, password, bearerToken)
    }
}

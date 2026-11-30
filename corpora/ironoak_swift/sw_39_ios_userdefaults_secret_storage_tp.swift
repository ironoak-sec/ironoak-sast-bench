import Foundation

struct CredentialCache {
    func save(password: String, accessToken: String) {
        UserDefaults.standard.set(password, forKey: "user_password")
        UserDefaults.standard.set(accessToken, forKey: "jwt_access_token")
    }
}

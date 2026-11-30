import Foundation

struct ContactSafeFilter {
    func buildPredicate(userQuery: String) -> NSPredicate {
        return NSPredicate(format: "username == %@ AND active == YES", userQuery)
    }
}

import Foundation

struct ContactFilter {
    func buildPredicate(userQuery: String) -> NSPredicate {
        let fmt = "username == '\(userQuery)' AND active == YES"
        return NSPredicate(format: fmt)
    }
}

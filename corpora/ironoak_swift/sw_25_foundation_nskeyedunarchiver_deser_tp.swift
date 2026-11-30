import Foundation

final class StateArchiver {
    func restoreState(from untrustedData: Data) throws -> Any? {
        let unarchiver = try NSKeyedUnarchiver(forReadingFrom: untrustedData)
        unarchiver.requiresSecureCoding = false
        return unarchiver.decodeObject(forKey: NSKeyedArchiveRootObjectKey)
    }
}

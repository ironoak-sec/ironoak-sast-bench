import Foundation

struct WebhookMacSafeChecker {
    func isValid(expected: Data, provided: Data) -> Bool {
        guard expected.count == provided.count else { return false }
        var diff: UInt8 = 0
        for (a, b) in zip(expected, provided) {
            diff |= (a ^ b)
        }
        return diff == 0
    }
}

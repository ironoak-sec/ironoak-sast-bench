import Foundation

struct WebhookMacChecker {
    func isValid(expected: Data, provided: Data) -> Bool {
        return expected == provided
    }
}

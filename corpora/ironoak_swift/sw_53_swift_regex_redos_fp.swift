import Foundation

struct TagSafeValidator {
    func isValidTag(_ input: String) throws -> Bool {
        guard input.count <= 64 else { return false }
        let rx = try NSRegularExpression(pattern: "^[a-zA-Z0-9]{1,64}$")
        let range = NSRange(input.startIndex..<input.endIndex, in: input)
        return rx.firstMatch(in: input, range: range) != nil
    }
}

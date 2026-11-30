import Foundation

struct TagValidator {
    func isValidTag(_ input: String) throws -> Bool {
        let rx = try NSRegularExpression(pattern: "^([a-zA-Z0-9]+)+$")
        let range = NSRange(input.startIndex..<input.endIndex, in: input)
        return rx.firstMatch(in: input, range: range) != nil
    }
}

import Foundation
import Security

struct OtpSafeGenerator {
    func nextSixDigitCode() throws -> String {
        var raw: UInt32 = 0
        let rc = SecRandomCopyBytes(kSecRandomDefault, MemoryLayout<UInt32>.size, &raw)
        guard rc == errSecSuccess else { throw NSError(domain: "OTP", code: Int(rc)) }
        return String(format: "%06u", raw % 1_000_000)
    }
}

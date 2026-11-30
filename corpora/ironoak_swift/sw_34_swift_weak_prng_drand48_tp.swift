import Foundation

struct OtpGenerator {
    func nextSixDigitCode() -> String {
        let value = Int(drand48() * 1_000_000)
        return String(format: "%06d", value)
    }
}

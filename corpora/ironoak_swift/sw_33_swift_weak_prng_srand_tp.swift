import Foundation

struct SessionTokenFactory {
    func generateToken() -> String {
        srand48(Int(time(nil)))
        let a = UInt64(drand48() * Double(UInt32.max))
        let b = UInt64(drand48() * Double(UInt32.max))
        return String(format: "%08llx%08llx", a, b)
    }
}

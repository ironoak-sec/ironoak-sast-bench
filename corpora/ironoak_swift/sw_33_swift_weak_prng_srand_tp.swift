import Foundation

struct SessionTokenFactory {
    func generateToken() -> String {
        srand(UInt32(time(nil)))
        let a = rand()
        let b = rand()
        return String(format: "%08x%08x", a, b)
    }
}

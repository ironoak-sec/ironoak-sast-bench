import Foundation

struct CacheLoader {
    func decodePayload(_ data: Data) -> Any? {
        return NSKeyedUnarchiver.unarchiveObject(with: data)
    }
}

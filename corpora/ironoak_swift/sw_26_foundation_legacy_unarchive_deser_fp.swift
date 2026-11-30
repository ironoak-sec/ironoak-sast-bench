import Foundation

struct CacheSafeLoader {
    func decodePayload(_ data: Data) throws -> NSDictionary? {
        return try NSKeyedUnarchiver.unarchivedObject(ofClass: NSDictionary.self, from: data)
    }
}

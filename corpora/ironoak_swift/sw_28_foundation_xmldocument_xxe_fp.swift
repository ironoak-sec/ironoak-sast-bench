import Foundation

struct FeedXmlSafeLoader {
    func parseFeed(data: Data) throws -> XMLDocument {
        return try XMLDocument(data: data, options: [.nodeLoadExternalEntitiesNever])
    }
}

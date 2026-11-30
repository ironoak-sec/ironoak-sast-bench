import Foundation

struct FeedXmlLoader {
    func parseFeed(data: Data) throws -> XMLDocument {
        return try XMLDocument(data: data, options: [.nodeLoadExternalEntitiesAlways])
    }
}

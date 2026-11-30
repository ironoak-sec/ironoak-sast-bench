import Foundation

final class LocalDocumentReader {
    func readFromDeepLink(relativePath: String) -> Data? {
        let docs = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
        let fileURL = docs.appendingPathComponent(relativePath)
        return FileManager.default.contents(atPath: fileURL.path)
    }
}

import Foundation

final class LocalDocumentSafeReader {
    func readFromDeepLink(relativePath: String) -> Data? {
        let docs = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0].standardizedFileURL
        let candidate = docs.appendingPathComponent(relativePath).standardizedFileURL
        guard candidate.path.hasPrefix(docs.path + "/") else {
            return nil
        }
        return FileManager.default.contents(atPath: candidate.path)
    }
}

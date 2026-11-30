import Foundation

struct BundleSafeUnpacker {
    func writeEntry(entryName: String, content: Data, rootDir: URL) throws {
        let canonicalRoot = rootDir.standardizedFileURL
        let dest = canonicalRoot.appendingPathComponent(entryName).standardizedFileURL
        guard dest.path.hasPrefix(canonicalRoot.path + "/") else {
            throw NSError(domain: "Unpack", code: 403)
        }
        try FileManager.default.createDirectory(at: dest.deletingLastPathComponent(), withIntermediateDirectories: true)
        try content.write(to: dest)
    }
}

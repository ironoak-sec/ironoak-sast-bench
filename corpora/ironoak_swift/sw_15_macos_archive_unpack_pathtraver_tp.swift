import Foundation

struct BundleUnpacker {
    func writeEntry(entryName: String, content: Data, rootDir: URL) throws {
        let dest = rootDir.appendingPathComponent(entryName)
        try FileManager.default.createDirectory(at: dest.deletingLastPathComponent(), withIntermediateDirectories: true)
        try content.write(to: dest)
    }
}

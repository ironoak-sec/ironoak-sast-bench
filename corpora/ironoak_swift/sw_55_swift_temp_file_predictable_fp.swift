import Foundation

struct CsvSafeExporter {
    func writeExport(csv: String) throws -> URL {
        let dir = FileManager.default.temporaryDirectory
        let url = dir.appendingPathComponent("acme_export_\(UUID().uuidString).csv")
        let data = Data(csv.utf8)
        FileManager.default.createFile(
            atPath: url.path,
            contents: data,
            attributes: [.posixPermissions: 0o600]
        )
        return url
    }
}

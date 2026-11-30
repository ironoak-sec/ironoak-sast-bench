import Foundation

struct AttachmentSafeWriter {
    private let uploadDir = URL(fileURLWithPath: "/var/uploads").standardizedFileURL

    func save(filename: String, payload: Data) throws {
        let leaf = URL(fileURLWithPath: filename).lastPathComponent
        guard !leaf.isEmpty, leaf != ".", leaf != ".." else {
            throw NSError(domain: "Upload", code: 400)
        }
        let target = uploadDir.appendingPathComponent(leaf).standardizedFileURL
        guard target.path.hasPrefix(uploadDir.path + "/") else {
            throw NSError(domain: "Upload", code: 403)
        }
        try payload.write(to: target)
    }
}

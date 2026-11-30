import Foundation

struct AttachmentWriter {
    func save(filename: String, payload: Data) throws {
        let target = URL(fileURLWithPath: "/var/uploads/\(filename)")
        try payload.write(to: target)
    }
}

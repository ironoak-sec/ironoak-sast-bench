import Foundation

struct PatientNoteSafeStore {
    func save(note: Data, to url: URL) throws {
        try note.write(to: url, options: [.completeFileProtection])
    }
}

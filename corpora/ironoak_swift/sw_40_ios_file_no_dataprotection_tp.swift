import Foundation

struct PatientNoteStore {
    func save(note: Data, to url: URL) throws {
        try note.write(to: url, options: [.noFileProtection])
    }
}

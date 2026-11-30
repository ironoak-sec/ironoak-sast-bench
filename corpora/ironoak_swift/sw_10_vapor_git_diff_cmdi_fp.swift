import Foundation
import Vapor

struct ReleaseNotesSafeHandler {
    func showDiff(req: Request) throws -> String {
        let rev = try req.query.get(String.self, at: "rev")
        guard rev.range(of: "^[0-9a-f]{7,40}$", options: .regularExpression) != nil else {
            throw Abort(.badRequest)
        }
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/usr/bin/git")
        p.arguments = ["-C", "/srv/repo", "show", "--stat", rev]
        let out = Pipe()
        p.standardOutput = out
        try p.run()
        p.waitUntilExit()
        return String(decoding: out.fileHandleForReading.readDataToEndOfFile(), as: UTF8.self)
    }
}

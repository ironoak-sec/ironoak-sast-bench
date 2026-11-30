import Foundation
import Vapor

struct ReleaseNotesHandler {
    func showDiff(req: Request) throws -> String {
        let rev = try req.query.get(String.self, at: "rev")
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/bin/sh")
        p.arguments = ["-c", "git -C /srv/repo show --stat \(rev)"]
        let out = Pipe()
        p.standardOutput = out
        try p.run()
        p.waitUntilExit()
        return String(decoding: out.fileHandleForReading.readDataToEndOfFile(), as: UTF8.self)
    }
}

import Foundation
import Vapor

struct OpsDiagnosticRoute {
    func ping(req: Request) throws -> String {
        let host = try req.query.get(String.self, at: "host")
        let proc = Process()
        proc.executableURL = URL(fileURLWithPath: "/bin/bash")
        proc.arguments = ["-c", "ping -c 1 \(host)"]
        let pipe = Pipe()
        proc.standardOutput = pipe
        try proc.run()
        proc.waitUntilExit()
        return String(data: pipe.fileHandleForReading.readDataToEndOfFile(), encoding: .utf8) ?? ""
    }
}

import Foundation
import Vapor

struct OpsDiagnosticSafeRoute {
    func ping(req: Request) throws -> String {
        let host = try req.query.get(String.self, at: "host")
        guard host.range(of: "^([0-9]{1,3}\\.){3}[0-9]{1,3}$", options: .regularExpression) != nil else {
            throw Abort(.badRequest)
        }
        let proc = Process()
        proc.executableURL = URL(fileURLWithPath: "/sbin/ping")
        proc.arguments = ["-c", "1", "--", host]
        let pipe = Pipe()
        proc.standardOutput = pipe
        try proc.run()
        proc.waitUntilExit()
        return String(data: pipe.fileHandleForReading.readDataToEndOfFile(), encoding: .utf8) ?? ""
    }
}

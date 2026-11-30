import Foundation
import Vapor

struct ReportDownloadSafeController {
    private let baseURL = URL(fileURLWithPath: "/srv/reports").standardizedFileURL

    func download(req: Request) throws -> Data {
        let name = try req.query.get(String.self, at: "file")
        let candidate = baseURL.appendingPathComponent(name).standardizedFileURL
        guard candidate.path.hasPrefix(baseURL.path + "/") else {
            throw Abort(.forbidden)
        }
        return try Data(contentsOf: candidate)
    }
}

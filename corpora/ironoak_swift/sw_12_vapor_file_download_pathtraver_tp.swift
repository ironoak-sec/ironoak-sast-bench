import Foundation
import Vapor

struct ReportDownloadController {
    func download(req: Request) throws -> Data {
        let name = try req.query.get(String.self, at: "file")
        let url = URL(fileURLWithPath: "/srv/reports").appendingPathComponent(name)
        return try Data(contentsOf: url)
    }
}

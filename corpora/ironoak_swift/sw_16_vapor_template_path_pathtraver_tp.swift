import Foundation
import Vapor

struct PageTemplateRoute {
    func servePage(req: Request) throws -> String {
        let page = try req.query.get(String.self, at: "page")
        return try String(contentsOfFile: "/srv/templates/\(page).html", encoding: .utf8)
    }
}

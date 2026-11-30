import Foundation
import Vapor

struct PageTemplateSafeRoute {
    private let pages: [String: String] = [
        "home": "/srv/templates/home.html",
        "pricing": "/srv/templates/pricing.html",
        "faq": "/srv/templates/faq.html"
    ]

    func servePage(req: Request) throws -> String {
        let key = try req.query.get(String.self, at: "page")
        guard let path = pages[key] else {
            throw Abort(.notFound)
        }
        return try String(contentsOfFile: path, encoding: .utf8)
    }
}

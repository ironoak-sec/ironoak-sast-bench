import Vapor

struct SsoCallbackRoute {
    func finish(req: Request) throws -> Response {
        let next = try req.query.get(String.self, at: "next")
        return req.redirect(to: next)
    }
}

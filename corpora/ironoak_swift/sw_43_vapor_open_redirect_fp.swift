import Vapor

struct SsoCallbackSafeRoute {
    func finish(req: Request) throws -> Response {
        let next = (try? req.query.get(String.self, at: "next")) ?? "/home"
        let safeTarget = (next.hasPrefix("/") && !next.hasPrefix("//")) ? next : "/home"
        return req.redirect(to: safeTarget)
    }
}

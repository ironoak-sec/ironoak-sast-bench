import Vapor

struct LocaleRedirectRoute {
    func setLocale(req: Request) throws -> Response {
        let locale = try req.query.get(String.self, at: "locale")
        var headers = HTTPHeaders()
        headers.replaceOrAdd(name: "X-App-Locale", value: locale)
        return Response(status: .ok, headers: headers)
    }
}

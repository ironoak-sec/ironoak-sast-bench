import Vapor

struct LocaleRedirectSafeRoute {
    private let supportedLocales: Set<String> = ["en-US", "fr-FR", "ja-JP", "de-DE"]

    func setLocale(req: Request) throws -> Response {
        let locale = (try? req.query.get(String.self, at: "locale")) ?? "en-US"
        let safe = supportedLocales.contains(locale) ? locale : "en-US"
        var headers = HTTPHeaders()
        headers.replaceOrAdd(name: "X-App-Locale", value: safe)
        return Response(status: .ok, headers: headers)
    }
}

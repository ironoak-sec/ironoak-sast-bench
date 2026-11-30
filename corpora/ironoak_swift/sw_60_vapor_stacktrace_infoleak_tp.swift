import Vapor

struct DiagnosticsErrorResponder {
    func renderError(_ error: Error) -> Response {
        let details = "Internal failure: \(String(reflecting: error))\n\(Thread.callStackSymbols.joined(separator: "\n"))"
        return Response(status: .internalServerError, body: .init(string: details))
    }
}

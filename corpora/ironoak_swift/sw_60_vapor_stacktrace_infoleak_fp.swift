import Vapor

struct DiagnosticsSafeErrorResponder {
    func renderError(_ error: Error, logger: Logger) -> Response {
        logger.error("Unhandled request error: \(String(reflecting: error))")
        return Response(status: .internalServerError, body: .init(string: "Internal server error"))
    }
}

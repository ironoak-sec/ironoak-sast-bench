import Vapor

struct HelpPageSafeRoute {
    func renderHelp(req: Request) -> Response {
        let body = "<p>Return to <a href='/dashboard'>dashboard</a></p>"
        return Response(status: .ok, headers: ["Content-Type": "text/html"], body: .init(string: body))
    }
}

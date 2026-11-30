import Vapor

struct HelpPageRoute {
    func renderHelp(req: Request) -> Response {
        let ref = req.headers.first(name: .referer) ?? "unknown"
        let body = "<p>Return to <a href='\(ref)'>previous page</a></p>"
        return Response(status: .ok, headers: ["Content-Type": "text/html"], body: .init(string: body))
    }
}

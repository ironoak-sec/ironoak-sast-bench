import Vapor

struct GreetingHtmlRoute {
    func greet(req: Request) throws -> Response {
        let name = try req.query.get(String.self, at: "name")
        let html = "<html><body><h1>Hello \(name)</h1></body></html>"
        var headers = HTTPHeaders()
        headers.add(name: .contentType, value: "text/html; charset=utf-8")
        return Response(status: .ok, headers: headers, body: .init(string: html))
    }
}

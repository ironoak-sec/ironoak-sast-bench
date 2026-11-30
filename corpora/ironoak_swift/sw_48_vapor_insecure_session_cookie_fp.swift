import Vapor

struct AuthCookieSafeHelper {
    func buildCookie(sessionId: String) -> HTTPCookies.Value {
        return HTTPCookies.Value(
            string: sessionId,
            isSecure: true,
            isHTTPOnly: true,
            sameSite: .strict
        )
    }
}

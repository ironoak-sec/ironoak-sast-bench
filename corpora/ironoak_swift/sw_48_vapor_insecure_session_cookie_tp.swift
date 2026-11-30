import Vapor

struct AuthCookieHelper {
    func buildCookie(sessionId: String) -> HTTPCookies.Value {
        return HTTPCookies.Value(
            string: sessionId,
            isSecure: false,
            isHTTPOnly: false,
            sameSite: .none
        )
    }
}

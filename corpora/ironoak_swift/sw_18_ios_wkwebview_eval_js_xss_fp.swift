import Foundation
import WebKit

final class WebBridgeSafeViewController {
    func injectProfile(webView: WKWebView, displayName: String) {
        webView.callAsyncJavaScript(
            "window.renderBanner(name);",
            arguments: ["name": displayName],
            in: nil,
            in: .page,
            completionHandler: nil
        )
    }
}

import Foundation
import WebKit

final class WebBridgeViewController {
    func injectProfile(webView: WKWebView, displayName: String) {
        let js = "window.renderBanner('\(displayName)');"
        webView.evaluateJavaScript(js, completionHandler: nil)
    }
}

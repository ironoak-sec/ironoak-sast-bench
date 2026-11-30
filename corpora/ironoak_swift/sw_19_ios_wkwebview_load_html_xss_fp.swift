import Foundation
import WebKit

final class SupportChatSafeViewer {
    private func escape(_ text: String) -> String {
        text.replacingOccurrences(of: "&", with: "&amp;")
            .replacingOccurrences(of: "<", with: "&lt;")
            .replacingOccurrences(of: ">", with: "&gt;")
    }

    func showMessage(webView: WKWebView, messageText: String) {
        let safe = escape(messageText)
        let doc = "<!doctype html><html><body><div>\(safe)</div></body></html>"
        webView.loadHTMLString(doc, baseURL: nil)
    }
}

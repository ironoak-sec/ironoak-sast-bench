import Foundation
import WebKit

final class SupportChatViewer {
    func showMessage(webView: WKWebView, messageHtml: String) {
        let doc = "<!doctype html><html><body><div>\(messageHtml)</div></body></html>"
        webView.loadHTMLString(doc, baseURL: nil)
    }
}

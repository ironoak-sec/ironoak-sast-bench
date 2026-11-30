import Foundation
import WebKit

struct WebViewConfigSafeBuilder {
    func makeSecureConfig() -> WKWebViewConfiguration {
        let config = WKWebViewConfiguration()
        config.preferences.setValue(false, forKey: "allowFileAccessFromFileURLs")
        config.setValue(false, forKey: "allowUniversalAccessFromFileURLs")
        config.defaultWebpagePreferences.allowsContentJavaScript = false
        return config
    }
}

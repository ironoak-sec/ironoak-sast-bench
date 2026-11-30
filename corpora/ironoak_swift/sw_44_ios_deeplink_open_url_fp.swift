import Foundation
import UIKit

struct DeepLinkSafeRouter {
    private let trustedHosts: Set<String> = ["app.example.com", "support.example.com"]

    func forward(rawTarget: String) {
        guard let url = URL(string: rawTarget),
              url.scheme == "https",
              let host = url.host,
              trustedHosts.contains(host) else {
            return
        }
        UIApplication.shared.open(url, options: [:], completionHandler: nil)
    }
}

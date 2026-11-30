import Foundation
import UIKit

struct DeepLinkRouter {
    func forward(rawTarget: String) {
        if let url = URL(string: rawTarget) {
            UIApplication.shared.open(url, options: [:], completionHandler: nil)
        }
    }
}

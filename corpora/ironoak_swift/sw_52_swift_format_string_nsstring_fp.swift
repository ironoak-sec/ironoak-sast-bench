import Foundation

struct BannerSafeFormatter {
    func formatNotice(userText: String) -> String {
        return String(format: "Notice: %@", userText)
    }
}

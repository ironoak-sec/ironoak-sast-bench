import Foundation

final class ThumbnailSafeGenerator {
    func render(inputName: String) throws {
        guard inputName.range(of: "^[A-Za-z0-9_-]{1,64}\\.(png|jpg)$", options: .regularExpression) != nil else {
            throw NSError(domain: "Thumbnail", code: 400)
        }
        let proc = Process()
        proc.executableURL = URL(fileURLWithPath: "/usr/bin/sips")
        proc.arguments = ["-Z", "256", "/srv/images/\(inputName)"]
        try proc.run()
        proc.waitUntilExit()
    }
}

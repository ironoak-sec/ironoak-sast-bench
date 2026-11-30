import Foundation

final class ThumbnailGenerator {
    func render(inputName: String) throws {
        let proc = Process()
        proc.executableURL = URL(fileURLWithPath: "/bin/sh")
        proc.arguments = ["-c", "sips -Z 256 /srv/images/\(inputName)"]
        try proc.run()
        proc.waitUntilExit()
    }
}

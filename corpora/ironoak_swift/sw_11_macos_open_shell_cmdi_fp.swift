import Foundation

final class AudioSafeTranscoder {
    func transcode(trackId: UUID) throws {
        let cleanId = trackId.uuidString
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/opt/homebrew/bin/ffmpeg")
        p.arguments = ["-i", "/srv/audio/\(cleanId).wav", "/srv/audio/\(cleanId).m4a"]
        try p.run()
        p.waitUntilExit()
    }
}

import Foundation

final class AudioTranscoder {
    func transcode(trackId: String) throws {
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/bin/sh")
        p.arguments = ["-c", "ffmpeg -i /srv/audio/\(trackId).wav /srv/audio/\(trackId).m4a"]
        try p.run()
        p.waitUntilExit()
    }
}

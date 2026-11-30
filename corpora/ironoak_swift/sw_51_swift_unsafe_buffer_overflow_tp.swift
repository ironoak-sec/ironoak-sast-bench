import Foundation

struct PacketDecoder {
    func copyHeader(source: UnsafeRawPointer, length: Int) -> [UInt8] {
        var header = [UInt8](repeating: 0, count: 16)
        header.withUnsafeMutableBytes { dst in
            memcpy(dst.baseAddress!, source, length)
        }
        return header
    }
}

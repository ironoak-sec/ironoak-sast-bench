import Foundation

struct PacketSafeDecoder {
    func copyHeader(source: UnsafeRawBufferPointer) throws -> [UInt8] {
        guard source.count <= 16 else {
            throw NSError(domain: "Packet", code: 400)
        }
        var header = [UInt8](repeating: 0, count: 16)
        header.withUnsafeMutableBytes { dst in
            dst.copyMemory(from: source)
        }
        return header
    }
}

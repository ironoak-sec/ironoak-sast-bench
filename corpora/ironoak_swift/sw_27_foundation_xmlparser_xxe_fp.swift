import Foundation

final class InvoiceXmlSafeReader {
    func parse(xmlData: Data) -> Bool {
        let parser = XMLParser(data: xmlData)
        parser.shouldResolveExternalEntities = false
        parser.externalEntityResolvingPolicy = .never
        return parser.parse()
    }
}

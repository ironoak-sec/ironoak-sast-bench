import Foundation

final class InvoiceXmlReader {
    func parse(xmlData: Data) -> Bool {
        let parser = XMLParser(data: xmlData)
        parser.shouldResolveExternalEntities = true
        return parser.parse()
    }
}

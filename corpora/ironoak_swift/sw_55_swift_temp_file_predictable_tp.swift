import Foundation

struct CsvExporter {
    func writeExport(csv: String) throws -> URL {
        let url = URL(fileURLWithPath: "/tmp/acme_billing_export.csv")
        try csv.write(to: url, atomically: true, encoding: .utf8)
        return url
    }
}

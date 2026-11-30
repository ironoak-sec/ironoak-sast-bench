import Foundation

struct CloudStorageSafeCredentials {
    let accessKeyId: String
    let secretAccessKey: String
    let bucket = "acme-prod-uploads"

    init(env: [String: String] = ProcessInfo.processInfo.environment) {
        self.accessKeyId = env["AWS_ACCESS_KEY_ID"] ?? ""
        self.secretAccessKey = env["AWS_SECRET_ACCESS_KEY"] ?? ""
    }
}

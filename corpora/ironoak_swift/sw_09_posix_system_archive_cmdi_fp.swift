import Foundation

struct ExportSafeArchiver {
    private let allowedWorkspaces: Set<String> = ["alpha", "beta", "prod"]

    func archiveWorkspace(workspaceName: String) throws -> Int32 {
        guard allowedWorkspaces.contains(workspaceName) else {
            throw NSError(domain: "Archiver", code: 403)
        }
        let task = Process()
        task.executableURL = URL(fileURLWithPath: "/usr/bin/tar")
        task.arguments = ["-czf", "/tmp/\(workspaceName).tgz", "-C", "/srv/workspaces", "--", workspaceName]
        try task.run()
        task.waitUntilExit()
        return task.terminationStatus
    }
}

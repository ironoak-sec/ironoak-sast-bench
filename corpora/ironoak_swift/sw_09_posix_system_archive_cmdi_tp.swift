import Foundation

struct ExportArchiver {
    func archiveWorkspace(workspaceName: String) throws -> Int32 {
        let task = Process()
        task.launchPath = "/bin/zsh"
        task.arguments = ["-c", "tar -czf /tmp/\(workspaceName).tgz /srv/workspaces/\(workspaceName)"]
        try task.run()
        task.waitUntilExit()
        return task.terminationStatus
    }
}

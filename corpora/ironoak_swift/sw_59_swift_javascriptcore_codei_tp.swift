import Foundation
import JavaScriptCore

struct FormulaRunner {
    func evaluate(userScript: String) -> String {
        let ctx = JSContext()
        return ctx?.evaluateScript(userScript)?.toString() ?? ""
    }
}

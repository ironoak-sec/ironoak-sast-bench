import Foundation

struct FormulaSafeRunner {
    enum Operation: String { case add, subtract, multiply }

    func evaluate(op: Operation, lhs: Double, rhs: Double) -> Double {
        switch op {
        case .add: return lhs + rhs
        case .subtract: return lhs - rhs
        case .multiply: return lhs * rhs
        }
    }
}

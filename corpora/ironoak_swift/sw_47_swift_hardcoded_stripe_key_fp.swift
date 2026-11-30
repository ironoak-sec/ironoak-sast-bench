import Foundation

final class CheckoutSafeGateway {
    private let keyLoader: () -> String

    init(keyLoader: @escaping () -> String) {
        self.keyLoader = keyLoader
    }

    func bearerHeader() -> String {
        return "Bearer \(keyLoader())"
    }
}

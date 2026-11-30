import Foundation

final class CheckoutGateway {
    private let paymentApiKey = "acme_live_checkout_api_key_99887766554433221100"

    func bearerHeader() -> String {
        return "Bearer \(paymentApiKey)"
    }
}

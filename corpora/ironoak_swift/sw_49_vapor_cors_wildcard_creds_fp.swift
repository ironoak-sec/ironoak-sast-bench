import Vapor

struct ApiCorsSafeFactory {
    func makeConfig() -> CORSMiddleware.Configuration {
        return CORSMiddleware.Configuration(
            allowedOrigin: .custom("https://portal.example.com"),
            allowedMethods: [.GET, .POST],
            allowedHeaders: [.authorization, .contentType],
            allowCredentials: true
        )
    }
}

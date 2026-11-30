import Vapor

struct ApiCorsFactory {
    func makeConfig() -> CORSMiddleware.Configuration {
        return CORSMiddleware.Configuration(
            allowedOrigin: .all,
            allowedMethods: [.GET, .POST, .PUT, .DELETE],
            allowedHeaders: [.authorization, .contentType],
            allowCredentials: true
        )
    }
}

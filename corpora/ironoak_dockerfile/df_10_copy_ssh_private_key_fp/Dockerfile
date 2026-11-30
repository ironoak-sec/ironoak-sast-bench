FROM rust:1.82-slim-bookworm AS builder
WORKDIR /src
COPY Cargo.toml Cargo.lock ./
COPY src ./src
RUN --mount=type=ssh cargo build --release

FROM debian:bookworm-20241016-slim
COPY --from=builder /src/target/release/api /usr/local/bin/api
USER 10001
CMD ["/usr/local/bin/api"]

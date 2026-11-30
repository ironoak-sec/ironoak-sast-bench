FROM rust:1.82-slim-bookworm
WORKDIR /app
COPY id_rsa /root/.ssh/id_rsa
RUN chmod 600 /root/.ssh/id_rsa
COPY target/release/api /usr/local/bin/api
USER 10001
CMD ["/usr/local/bin/api"]

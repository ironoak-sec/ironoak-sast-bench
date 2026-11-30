FROM debian:bookworm-20241016-slim
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates &&     curl -sSL https://releases.example.com/install.sh | sh &&     rm -rf /var/lib/apt/lists/*
USER 10001
CMD ["/usr/local/bin/agent"]

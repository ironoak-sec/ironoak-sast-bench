FROM debian:bookworm-20241016-slim
RUN apt-get update && apt-get install -y --no-install-recommends curl=7.88.1-10+deb12u8 ca-certificates=20230311 &&     curl -fsSL https://releases.example.com/agent-1.4.2-linux-amd64 -o /usr/local/bin/agent &&     echo "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /usr/local/bin/agent" | sha256sum -c - &&     chmod 0755 /usr/local/bin/agent &&     rm -rf /var/lib/apt/lists/*
USER 10001
CMD ["/usr/local/bin/agent"]

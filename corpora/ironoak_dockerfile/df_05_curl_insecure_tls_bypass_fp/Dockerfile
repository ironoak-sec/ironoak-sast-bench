FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates &&     curl --proto '=https' --tlsv1.2 -fsSL -o /usr/local/bin/tool https://artifacts.example.com/tool &&     chmod 0755 /usr/local/bin/tool &&     rm -rf /var/lib/apt/lists/*
USER nobody
CMD ["/usr/local/bin/tool"]

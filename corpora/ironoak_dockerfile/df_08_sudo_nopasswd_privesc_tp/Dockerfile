FROM debian:bookworm-20241016-slim
RUN apt-get update && apt-get install -y --no-install-recommends sudo &&     useradd -m -u 10001 appuser &&     echo "appuser ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/appuser &&     rm -rf /var/lib/apt/lists/*
USER appuser
CMD ["/bin/sh"]

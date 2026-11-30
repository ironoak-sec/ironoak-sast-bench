#!/usr/bin/env python3
"""Build `corpora/ironoak_dockerfile/` — 24 strictly unique, realistic Dockerfile SAST cases (12 TP / 12 TN).

Complements Checkmarx KICS Dockerfile (266 cases) with security classes KICS misses
or under-represents: hardcoded ENV/ARG secrets (CWE-798), TLS verification bypass
(CWE-295), curl|sh remote code execution (CWE-829), privilege escalation via sudo
NOPASSWD and chmod 777 (CWE-250/CWE-732), and multi-stage secret leakage.
Every case is placed at `<case_slug>/Dockerfile` for universal scanner discovery.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "corpora" / "ironoak_dockerfile"

PAIRS: list[tuple[str, str, str, str, str, str]] = [
    (
        "hardcoded_aws_env_secret",
        "CWE-798",
        "secrets",
        "Hardcoded AWS access key and secret baked into ENV layer",
        """\
FROM python:3.12-slim-bookworm
WORKDIR /app
ENV AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
ENV AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
COPY app.py /app/
USER 10001
CMD ["python3", "/app/app.py"]
""",
        """\
FROM python:3.12-slim-bookworm
WORKDIR /app
ENV AWS_REGION=us-east-1
COPY app.py /app/
USER 10001
CMD ["python3", "/app/app.py"]
""",
    ),
    (
        "hardcoded_db_password_arg",
        "CWE-798",
        "secrets",
        "Hardcoded PostgreSQL password in ARG/ENV instruction",
        """\
FROM node:22-alpine3.20
WORKDIR /srv/api
ARG DB_PASSWORD=ProdPostgresSecret!2026
ENV DATABASE_URL=postgres://admin:${DB_PASSWORD}@db.internal:5432/app
COPY dist/ /srv/api/dist/
USER node
CMD ["node", "dist/server.js"]
""",
        """\
FROM node:22-alpine3.20
WORKDIR /srv/api
ENV NODE_ENV=production
COPY dist/ /srv/api/dist/
USER node
CMD ["node", "dist/server.js"]
""",
    ),
    (
        "hardcoded_github_token_clone",
        "CWE-798",
        "secrets",
        "Hardcoded GitHub PAT embedded in RUN git clone URL",
        """\
FROM alpine:3.20.3
RUN apk add --no-cache git=2.45.2-r0 && \
    git clone https://ghp_1234567890abcdef1234567890abcdef1234@github.com/acme/private-sdk.git /opt/sdk
USER 65534
ENTRYPOINT ["/bin/sh"]
""",
        """\
FROM alpine:3.20.3
RUN apk add --no-cache git=2.45.2-r0
RUN --mount=type=secret,id=gh_token \
    TOKEN=$(cat /run/secrets/gh_token) && \
    git clone "https://x-access-token:${TOKEN}@github.com/acme/private-sdk.git" /opt/sdk
USER 65534
ENTRYPOINT ["/bin/sh"]
""",
    ),
    (
        "curl_pipe_sh_install",
        "CWE-829",
        "vuln_dep",
        "Unverified curl | sh remote script execution during image build",
        """\
FROM debian:bookworm-20241016-slim
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates && \
    curl -sSL https://releases.example.com/install.sh | sh && \
    rm -rf /var/lib/apt/lists/*
USER 10001
CMD ["/usr/local/bin/agent"]
""",
        """\
FROM debian:bookworm-20241016-slim
RUN apt-get update && apt-get install -y --no-install-recommends curl=7.88.1-10+deb12u8 ca-certificates=20230311 && \
    curl -fsSL https://releases.example.com/agent-1.4.2-linux-amd64 -o /usr/local/bin/agent && \
    echo "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /usr/local/bin/agent" | sha256sum -c - && \
    chmod 0755 /usr/local/bin/agent && \
    rm -rf /var/lib/apt/lists/*
USER 10001
CMD ["/usr/local/bin/agent"]
""",
    ),
    (
        "curl_insecure_tls_bypass",
        "CWE-295",
        "crypto",
        "curl -k disabling TLS certificate verification during build",
        """\
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends curl && \
    curl -k -o /usr/local/bin/tool https://artifacts.example.com/tool && \
    chmod 0755 /usr/local/bin/tool && \
    rm -rf /var/lib/apt/lists/*
USER nobody
CMD ["/usr/local/bin/tool"]
""",
        """\
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates && \
    curl --proto '=https' --tlsv1.2 -fsSL -o /usr/local/bin/tool https://artifacts.example.com/tool && \
    chmod 0755 /usr/local/bin/tool && \
    rm -rf /var/lib/apt/lists/*
USER nobody
CMD ["/usr/local/bin/tool"]
""",
    ),
    (
        "wget_no_check_certificate",
        "CWE-295",
        "crypto",
        "wget --no-check-certificate bypassing HTTPS trust verification",
        """\
FROM alpine:3.20.3
RUN wget --no-check-certificate -O /opt/bundle.tar.gz https://downloads.example.com/bundle.tar.gz && \
    tar -xzf /opt/bundle.tar.gz -C /opt && \
    rm /opt/bundle.tar.gz
USER 10001
CMD ["/opt/run"]
""",
        """\
FROM alpine:3.20.3
RUN apk add --no-cache ca-certificates=20240705-r0 && \
    wget -O /opt/bundle.tar.gz https://downloads.example.com/bundle.tar.gz && \
    tar -xzf /opt/bundle.tar.gz -C /opt && \
    rm /opt/bundle.tar.gz
USER 10001
CMD ["/opt/run"]
""",
    ),
    (
        "pip_trusted_host_bypass",
        "CWE-295",
        "crypto",
        "pip install --trusted-host disabling TLS verification for packages",
        """\
FROM python:3.12-slim-bookworm
WORKDIR /srv/worker
COPY requirements.txt /srv/worker/
RUN pip install --no-cache-dir --trusted-host pypi.example.com -r requirements.txt
USER 10001
CMD ["python3", "-m", "worker"]
""",
        """\
FROM python:3.12-slim-bookworm
WORKDIR /srv/worker
COPY requirements.txt /srv/worker/
RUN pip install --no-cache-dir --require-hashes -r requirements.txt
USER 10001
CMD ["python3", "-m", "worker"]
""",
    ),
    (
        "sudo_nopasswd_privesc",
        "CWE-250",
        "misconfig",
        "Granting container user passwordless root sudo privileges",
        """\
FROM debian:bookworm-20241016-slim
RUN apt-get update && apt-get install -y --no-install-recommends sudo && \
    useradd -m -u 10001 appuser && \
    echo "appuser ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/appuser && \
    rm -rf /var/lib/apt/lists/*
USER appuser
CMD ["/bin/sh"]
""",
        """\
FROM debian:bookworm-20241016-slim
RUN useradd -m -u 10001 appuser
WORKDIR /home/appuser
USER appuser
CMD ["/bin/sh"]
""",
    ),
    (
        "world_writable_chmod_777",
        "CWE-732",
        "misconfig",
        "Setting chmod 777 on application directory and binaries",
        """\
FROM golang:1.23-alpine3.20
WORKDIR /opt/service
COPY bin/service /opt/service/service
RUN chmod -R 777 /opt/service
USER 10001
ENTRYPOINT ["/opt/service/service"]
""",
        """\
FROM golang:1.23-alpine3.20
WORKDIR /opt/service
COPY --chown=10001:10001 bin/service /opt/service/service
RUN chmod 0550 /opt/service/service
USER 10001
ENTRYPOINT ["/opt/service/service"]
""",
    ),
    (
        "copy_ssh_private_key",
        "CWE-798",
        "secrets",
        "Copying SSH private key into final container filesystem",
        """\
FROM rust:1.82-slim-bookworm
WORKDIR /app
COPY id_rsa /root/.ssh/id_rsa
RUN chmod 600 /root/.ssh/id_rsa
COPY target/release/api /usr/local/bin/api
USER 10001
CMD ["/usr/local/bin/api"]
""",
        """\
FROM rust:1.82-slim-bookworm AS builder
WORKDIR /src
COPY Cargo.toml Cargo.lock ./
COPY src ./src
RUN --mount=type=ssh cargo build --release

FROM debian:bookworm-20241016-slim
COPY --from=builder /src/target/release/api /usr/local/bin/api
USER 10001
CMD ["/usr/local/bin/api"]
""",
    ),
    (
        "add_remote_http_tarball",
        "CWE-829",
        "vuln_dep",
        "ADD fetching unencrypted remote HTTP tarball without checksum",
        """\
FROM alpine:3.20.3
WORKDIR /opt/app
ADD http://downloads.example.com/release/app-latest.tar.gz /opt/app/
USER 10001
CMD ["/opt/app/start"]
""",
        """\
FROM alpine:3.20.3
WORKDIR /opt/app
COPY --chown=10001:10001 release/app-1.2.0.tar.gz /opt/app/
RUN tar -xzf /opt/app/app-1.2.0.tar.gz -C /opt/app && rm /opt/app/app-1.2.0.tar.gz
USER 10001
CMD ["/opt/app/start"]
""",
    ),
    (
        "root_user_with_latest_base",
        "CWE-250",
        "misconfig",
        "Running production service as root on unpinned :latest image",
        """\
FROM ubuntu:latest
WORKDIR /srv/billing
COPY billing-server /srv/billing/billing-server
EXPOSE 8080
USER root
CMD ["/srv/billing/billing-server"]
""",
        """\
FROM ubuntu:24.04@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
WORKDIR /srv/billing
RUN useradd -r -u 10001 billing
COPY --chown=10001:10001 billing-server /srv/billing/billing-server
EXPOSE 8080
USER 10001
HEALTHCHECK --interval=30s --timeout=3s CMD ["/srv/billing/billing-server", "--health"]
CMD ["/srv/billing/billing-server"]
""",
    ),
]


def main() -> None:
    assert len(PAIRS) == 12, f"Expected 12 pairs, got {len(PAIRS)}"
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)

    cases: list[dict[str, Any]] = []
    for idx, (slug, cwe, fam, desc, tp_code, tn_code) in enumerate(PAIRS, start=1):
        for tag, is_vuln, code in (("tp", True, tp_code), ("fp", False, tn_code)):
            case_dir = OUT / f"df_{idx:02d}_{slug}_{tag}"
            case_dir.mkdir(parents=True, exist_ok=True)
            fpath = case_dir / "Dockerfile"
            fpath.write_text(code, encoding="utf-8")
            rel = fpath.relative_to(ROOT).as_posix()
            cases.append({
                "id": f"ironoak_dockerfile/{case_dir.name}",
                "language": "dockerfile",
                "tier": "ironoak_dockerfile",
                "expected_vulnerable": is_vuln,
                "cwe": cwe,
                "cwe_family": fam,
                "target_file": rel,
                "files": [rel],
                "description": f"Dockerfile ({tag}): {desc}",
            })

    manifest = {
        "schema_version": 1,
        "corpus": "ironoak_dockerfile",
        "license": "MIT",
        "total_cases": len(cases),
        "cases": cases,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"[ok] ironoak_dockerfile: {len(cases)} cases ({len(PAIRS)} TP / {len(PAIRS)} TN)")


if __name__ == "__main__":
    main()

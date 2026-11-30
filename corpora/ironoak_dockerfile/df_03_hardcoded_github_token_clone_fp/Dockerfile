FROM alpine:3.20.3
RUN apk add --no-cache git=2.45.2-r0
RUN --mount=type=secret,id=gh_token     TOKEN=$(cat /run/secrets/gh_token) &&     git clone "https://x-access-token:${TOKEN}@github.com/acme/private-sdk.git" /opt/sdk
USER 65534
ENTRYPOINT ["/bin/sh"]

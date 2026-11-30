FROM alpine:3.20.3
RUN apk add --no-cache git=2.45.2-r0 &&     git clone https://ghp_1234567890abcdef1234567890abcdef1234@github.com/acme/private-sdk.git /opt/sdk
USER 65534
ENTRYPOINT ["/bin/sh"]

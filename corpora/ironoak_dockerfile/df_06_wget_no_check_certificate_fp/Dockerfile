FROM alpine:3.20.3
RUN apk add --no-cache ca-certificates=20240705-r0 &&     wget -O /opt/bundle.tar.gz https://downloads.example.com/bundle.tar.gz &&     tar -xzf /opt/bundle.tar.gz -C /opt &&     rm /opt/bundle.tar.gz
USER 10001
CMD ["/opt/run"]

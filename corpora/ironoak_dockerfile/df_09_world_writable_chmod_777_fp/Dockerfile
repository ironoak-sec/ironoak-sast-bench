FROM golang:1.23-alpine3.20
WORKDIR /opt/service
COPY --chown=10001:10001 bin/service /opt/service/service
RUN chmod 0550 /opt/service/service
USER 10001
ENTRYPOINT ["/opt/service/service"]

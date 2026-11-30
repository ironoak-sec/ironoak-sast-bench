FROM golang:1.23-alpine3.20
WORKDIR /opt/service
COPY bin/service /opt/service/service
RUN chmod -R 777 /opt/service
USER 10001
ENTRYPOINT ["/opt/service/service"]

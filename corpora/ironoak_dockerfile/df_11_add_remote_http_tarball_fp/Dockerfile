FROM alpine:3.20.3
WORKDIR /opt/app
COPY --chown=10001:10001 release/app-1.2.0.tar.gz /opt/app/
RUN tar -xzf /opt/app/app-1.2.0.tar.gz -C /opt/app && rm /opt/app/app-1.2.0.tar.gz
USER 10001
CMD ["/opt/app/start"]

FROM alpine:3.20.3
RUN wget --no-check-certificate -O /opt/bundle.tar.gz https://downloads.example.com/bundle.tar.gz &&     tar -xzf /opt/bundle.tar.gz -C /opt &&     rm /opt/bundle.tar.gz
USER 10001
CMD ["/opt/run"]

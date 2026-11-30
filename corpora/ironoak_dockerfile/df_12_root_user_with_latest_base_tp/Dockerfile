FROM ubuntu:latest
WORKDIR /srv/billing
COPY billing-server /srv/billing/billing-server
EXPOSE 8080
USER root
CMD ["/srv/billing/billing-server"]

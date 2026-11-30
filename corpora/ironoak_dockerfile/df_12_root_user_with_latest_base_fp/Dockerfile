FROM ubuntu:24.04@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
WORKDIR /srv/billing
RUN useradd -r -u 10001 billing
COPY --chown=10001:10001 billing-server /srv/billing/billing-server
EXPOSE 8080
USER 10001
HEALTHCHECK --interval=30s --timeout=3s CMD ["/srv/billing/billing-server", "--health"]
CMD ["/srv/billing/billing-server"]

FROM node:22-alpine3.20
WORKDIR /srv/api
ARG DB_PASSWORD=ProdPostgresSecret!2026
ENV DATABASE_URL=postgres://admin:${DB_PASSWORD}@db.internal:5432/app
COPY dist/ /srv/api/dist/
USER node
CMD ["node", "dist/server.js"]

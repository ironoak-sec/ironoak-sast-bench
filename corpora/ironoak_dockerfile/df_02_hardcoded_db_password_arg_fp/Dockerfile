FROM node:22-alpine3.20
WORKDIR /srv/api
ENV NODE_ENV=production
COPY dist/ /srv/api/dist/
USER node
CMD ["node", "dist/server.js"]

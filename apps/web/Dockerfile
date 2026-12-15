FROM node:22-alpine
WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1 API_ORIGIN=http://api:8000
COPY package.json prepare-labs.cjs ./
RUN npm install --no-audit --no-fund
COPY tsconfig.json next.config.mjs ./
COPY app ./app
RUN npm run check && npm run build
USER node
CMD ["npm","start","--","--hostname","0.0.0.0"]

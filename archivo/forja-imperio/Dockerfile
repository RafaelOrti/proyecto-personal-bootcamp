# La Forja del Imperio — imagen de producción (front + back en un solo servicio).
# Multi-stage: compila el cliente (Vite) y el servidor (tsc), y en runtime el
# backend Express sirve el build estático del cliente + la API en el mismo origen.

# ---- 1. Build del cliente ----
FROM node:22-alpine AS client
WORKDIR /client
COPY client/package*.json ./
RUN npm ci
COPY client/ ./
RUN npm run build

# ---- 2. Build del servidor (TypeScript -> dist) ----
FROM node:22-alpine AS server-build
WORKDIR /server
COPY server/package*.json ./
RUN npm ci
COPY server/ ./
RUN npm run build

# ---- 3. Dependencias de producción del servidor ----
FROM node:22-alpine AS server-deps
WORKDIR /server
COPY server/package*.json ./
RUN npm ci --omit=dev

# ---- 4. Runtime ----
FROM node:22-alpine AS runtime
WORKDIR /app/server
ENV NODE_ENV=production
ENV CLIENT_DIST=/app/client/dist
ENV PORT=4100
COPY --from=server-deps /server/node_modules ./node_modules
COPY --from=server-build /server/dist ./dist
COPY server/package.json ./package.json
COPY --from=client /client/dist /app/client/dist
EXPOSE 4100
CMD ["node", "dist/index.js"]

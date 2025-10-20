# Frontend Dockerfile (Vite + React)
FROM node:20-alpine AS builder
WORKDIR /app
COPY ./frontend/package.json ./frontend/package-lock.json* ./frontend/
COPY ./frontend/ ./frontend/
RUN cd frontend && npm install && npm run build

FROM nginx:stable-alpine
COPY --from=builder /app/frontend/dist /usr/share/nginx/html
EXPOSE 80
CMD ["/usr/sbin/nginx", "-g", "daemon off;"]

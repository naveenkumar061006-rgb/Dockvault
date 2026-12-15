FROM alpine:3.22 AS builder

WORKDIR /app

COPY index.html style.css script.js ./

RUN mkdir -p /build && \
    cp index.html style.css script.js /build/

FROM nginx:alpine

COPY --from=builder /build/ /usr/share/nginx/html/

COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]

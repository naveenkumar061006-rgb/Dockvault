FROM alpine:3.22

WORKDIR /app

COPY backup.sh .

RUN chmod +x backup.sh

ENV BACKUP_INTERVAL=60

CMD ["./backup.sh"]

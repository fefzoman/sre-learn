FROM alpine:3.22 AS compile
RUN apk add --no-cache build-base
WORKDIR /lab
COPY Makefile ./
COPY src/ src/
RUN make all
FROM alpine:3.22
COPY --from=compile /lab/bin/ /opt/lab/
COPY data/ /data/
USER 10001:10001
WORKDIR /tmp
CMD ["/opt/lab/check", "/data/good.txt"]

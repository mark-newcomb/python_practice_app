FROM alpine:latest

WORKDIR /app

COPY ./target/dist/python_practice_app-1.0.dev0/dist/python_practice_app-1.0.dev0.tar.gz .

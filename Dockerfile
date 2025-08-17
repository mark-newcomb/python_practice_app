FROM alpine:latest

WORKDIR /app

COPY ./target/dist/python_practice_app-1.0.dev0/dist/python_practice_app-1.0.dev0.tar.gz .

RUN apk add pipx
RUN tar -xzf python_practice_app-1.0.dev0.tar.gz

CMD ["python3", "python_practice_app-1.0.dev0/app.py"]

# Pushed to DockerHub : mnewcomb67/python_practice
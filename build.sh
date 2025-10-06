if sudo docker ps -a --format '{{.Names}}' | grep -q '^fastapi-starter-project
; then
    sudo docker stop fastapi-starter-project && sudo docker rm fastapi-starter-project &&
    sudo docker build -t fastapi-starter-project . &&
    sudo docker run -v ./uploads:/app/uploads --name fastapi-starter-project --env-file .env -p 8181:8080 -d fastapi-starter-project
else
    sudo docker build -t fastapi-starter-project . &&
    sudo docker run -v ./uploads:/app/uploads --name fastapi-starter-project --env-file .env -p 8181:8080 -d fastapi-starter-project
fi

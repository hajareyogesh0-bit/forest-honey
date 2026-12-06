FROM nginx:1.27-alpine
COPY index.html /usr/share/nginx/html/index.html
COPY CSS/ /usr/share/nginx/html/CSS/
COPY JS/ /usr/share/nginx/html/JS/
EXPOSE 80

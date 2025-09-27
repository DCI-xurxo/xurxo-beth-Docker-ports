
FROM python:3.11-slim

WORKDIR /app-xurxo

COPY server.py .

EXPOSE 5000

CMD ["python", "server.py"]
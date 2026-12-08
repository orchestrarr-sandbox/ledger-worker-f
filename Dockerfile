# End-of-life base image, root user, no health check, on purpose
FROM python:3.7
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
# Backups (backup.sh) are written here; a volume keeps them outside the container's writable layer
VOLUME /var/backups/ledger
EXPOSE 5000
CMD ["python", "app.py"]

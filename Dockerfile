# Use a small official Python image as the base
FROM python:3.12-slim

# Make Python print straight to the console (no output buffering)
ENV PYTHONUNBUFFERED=1

# Folder inside the container where the app will live
WORKDIR /app

# Copy the program into the container
COPY garden_advice.py .

# Command that runs when the container starts
CMD ["python", "garden_advice.py"]

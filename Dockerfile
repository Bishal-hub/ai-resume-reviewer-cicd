# Use a slim official Python image to minimize disk usage
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first so Docker caches the pip install layer
COPY requirements.txt .

# Install dependencies without storing pip cache files (saves EBS space)
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files into /app
COPY app.py .

# Document that the container listens on port 8000
EXPOSE 8000

# Start FastAPI with Uvicorn, binding to all network interfaces
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]

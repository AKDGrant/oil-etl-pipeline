# Use a lightweight Python image
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Install pandas (the only library we need for cleaning)
RUN pip install pandas

# Copy the script into the container
COPY transform.py .

# Run the script when the container starts
CMD ["python", "transform.py"]

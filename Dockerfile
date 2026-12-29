
# Use the official Python 3.12 slim image as the base image.
# This provides Python and a lightweight Linux environment.
FROM python:3.12-slim

# Set /app as the working directory inside the Docker container.
# All subsequent relative file operations will use this directory.
WORKDIR /app

# Copy requirements.txt from the project folder on the host machine
# into the current working directory (/app) inside the container.
COPY requirements.txt .

# Install all Python dependencies listed in requirements.txt.
# --no-cache-dir prevents pip from storing unnecessary installation cache files.
# -r tells pip to read and install packages from the requirements.txt file.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source file (app.py) from the host machine
# into the /app directory inside the container.
COPY app.py .

# Create a new Linux user called appuser and create its home directory.
# Then change ownership of /app and all its contents to appuser.
# This helps ensure the application can run without root privileges.
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

# Switch from the root user to appuser.
# Subsequent instructions and the application process will run as appuser by default.
USER appuser

# Document that the application listens on port 5000.
# This does not automatically publish the port to the host machine.
EXPOSE 5000

# Specify the default command to execute when the container starts.
# This launches the Python application using app.py.
CMD ["python", "app.py"]

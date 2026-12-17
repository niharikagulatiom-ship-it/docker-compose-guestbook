# Start from a ready-made image that already has Python 3.12 installed.
# "slim" = a smaller version, so it downloads and builds faster.
FROM python:3.12-slim

# Set the working folder INSIDE the container.
# All next commands run from /app (it is created if it does not exist).
WORKDIR /app

# Copy ONLY requirements.txt first (from our laptop into /app).
# Reason: Docker caches each step. If the code changes but the libraries
# do not, Docker reuses the cached pip install step and builds faster.
COPY requirements.txt .

# Install the Python libraries (Flask and psycopg2).
# --no-cache-dir = do not keep pip's download cache, so the image stays small.
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the rest of our project files (app.py etc.) into /app.
# First "." = our folder on the laptop, second "." = /app in the container.
COPY . .

# The command that runs when the container starts: python app.py
# CMD runs at start time. RUN (above) runs only at build time.
CMD ["python", "app.py"]
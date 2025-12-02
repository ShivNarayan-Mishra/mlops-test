# 1. Base Image: Start with a lightweight Python Linux setup
# We use 3.10-slim because it's small and stable
FROM python:3.10-slim

# 2. Setup: Set the working directory inside the container
WORKDIR /app

# 3. Muscles: Copy requirements and install them
# We copy just this file first to use Docker caching (speeds up re-builds)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Brain & Body: Copy the rest of the code
COPY src/ src/

# 5. Access: Expose the port the app runs on
EXPOSE 8000

# 6. Action: The command to start the server
# We bind to 0.0.0.0 so the outside world can reach it
CMD ["uvicorn", "src.api.api:app", "--host", "0.0.0.0", "--port", "8000"]
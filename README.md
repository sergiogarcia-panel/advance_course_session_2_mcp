# MCP Math Server

- Run the server with `python src\server.py` in an independent terminal
- Use the inspector when the server is running: `mcp dev src\server.py`
- Run the client with `python src\client.py`
- Dockerize the server with

```bash
# Move to the server directory
cd src

# Build the Docker image
docker build -t mcp-math-server:latest .

# Run the container
docker run -d --name mcp-math -p 8000:8000 mcp-math-server:latest

# Check logs
docker logs mcp-math

# Stop the container
docker stop mcp-math

# Remove the container
docker rm mcp-math
```

- Test the server with the client again, making sure to point to the correct host and port if needed.
- Run the openai client.
- Integrate the MCP in vscode:
    - Upload the image to Docker Hub (alternatively run the container or the server locally)
    - ctrl + shift + p -> MCP: add server
    - ctrl + shift + p -> MCP: open user configuration (to see how the MCP has been added to the config file)
    - ctrl + shift + x (to see the MCP extension (disabled due to company policy))
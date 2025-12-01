import requests
import json
import sys

# Redirect output to file
sys.stdout = open('C:\\Users\\User\\Documents\\digital-twin-workshop\\test_results.txt', 'w')

print("Testing MCP Server at http://localhost:3000/api/mcp\n")

# Test GET request
print("=== GET Request (Server Info) ===")
try:
    response = requests.get("http://localhost:3000/api/mcp")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")

# Test POST - ping
print("\n=== POST Request (ping method) ===")
try:
    payload = {
        "jsonrpc": "2.0",
        "method": "ping",
        "id": 1
    }
    response = requests.post("http://localhost:3000/api/mcp", json=payload)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")

# Test POST - capabilities
print("\n=== POST Request (capabilities method) ===")
try:
    payload = {
        "jsonrpc": "2.0",
        "method": "capabilities",
        "id": 2
    }
    response = requests.post("http://localhost:3000/api/mcp", json=payload)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")

# Test POST - health
print("\n=== POST Request (health method) ===")
try:
    payload = {
        "jsonrpc": "2.0",
        "method": "health",
        "id": 3
    }
    response = requests.post("http://localhost:3000/api/mcp", json=payload)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")

print("\nTest completed!")

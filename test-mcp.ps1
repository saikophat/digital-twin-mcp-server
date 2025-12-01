# Test MCP Server Endpoint
$outputFile = "C:\Users\User\Documents\mydigitaltwin\test-results.txt"
"Testing MCP Server at http://localhost:3000/api/mcp`n" | Out-File -FilePath $outputFile
Write-Host "Testing MCP Server at http://localhost:3000/api/mcp" -ForegroundColor Cyan

# Test GET request (server info)
"`n=== GET Request (Server Info) ===" | Out-File -FilePath $outputFile -Append
Write-Host "`n=== GET Request (Server Info) ===" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Get
    $jsonResult = $response | ConvertTo-Json -Depth 10
    $jsonResult | Out-File -FilePath $outputFile -Append
    Write-Host $jsonResult
} catch {
    "Error: $_" | Out-File -FilePath $outputFile -Append
    Write-Host "Error: $_" -ForegroundColor Red
}

# Test POST request - ping
"`n=== POST Request (ping method) ===" | Out-File -FilePath $outputFile -Append
Write-Host "`n=== POST Request (ping method) ===" -ForegroundColor Yellow
try {
    $body = @{
        jsonrpc = "2.0"
        method = "ping"
        id = 1
    } | ConvertTo-Json

    $response = Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Post -Body $body -ContentType "application/json"
    $jsonResult = $response | ConvertTo-Json -Depth 10
    $jsonResult | Out-File -FilePath $outputFile -Append
    Write-Host $jsonResult
} catch {
    "Error: $_" | Out-File -FilePath $outputFile -Append
    Write-Host "Error: $_" -ForegroundColor Red
}

# Test POST request - capabilities
"`n=== POST Request (capabilities method) ===" | Out-File -FilePath $outputFile -Append
Write-Host "`n=== POST Request (capabilities method) ===" -ForegroundColor Yellow
try {
    $body = @{
        jsonrpc = "2.0"
        method = "capabilities"
        id = 2
    } | ConvertTo-Json

    $response = Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Post -Body $body -ContentType "application/json"
    $jsonResult = $response | ConvertTo-Json -Depth 10
    $jsonResult | Out-File -FilePath $outputFile -Append
    Write-Host $jsonResult
} catch {
    "Error: $_" | Out-File -FilePath $outputFile -Append
    Write-Host "Error: $_" -ForegroundColor Red
}

# Test POST request - health check
"`n=== POST Request (health method) ===" | Out-File -FilePath $outputFile -Append
Write-Host "`n=== POST Request (health method) ===" -ForegroundColor Yellow
try {
    $body = @{
        jsonrpc = "2.0"
        method = "health"
        id = 3
    } | ConvertTo-Json

    $response = Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Post -Body $body -ContentType "application/json"
    $jsonResult = $response | ConvertTo-Json -Depth 10
    $jsonResult | Out-File -FilePath $outputFile -Append
    Write-Host $jsonResult
} catch {
    "Error: $_" | Out-File -FilePath $outputFile -Append
    Write-Host "Error: $_" -ForegroundColor Red
}

"`nTest completed!" | Out-File -FilePath $outputFile -Append
Write-Host "`nTest completed!" -ForegroundColor Green
Write-Host "Results saved to $outputFile" -ForegroundColor Green

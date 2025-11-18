# Claude Desktop Troubleshooting Guide

## 🔧 Common Issues and Solutions

This guide helps you diagnose and fix issues when connecting Claude Desktop to your digital twin MCP server.

---

## 🚨 Issue 1: MCP Server Not Found

### Symptoms:
- Claude Desktop doesn't show "digital-twin" server
- No response when asking about your profile
- Error messages about MCP connection

### Diagnostic Steps:

#### Step 1: Verify Server is Running

```powershell
# Check if dev server is running
Get-Process -Name node -ErrorAction SilentlyContinue
```

If no process found:
```powershell
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev
```

#### Step 2: Test Server Directly

```powershell
# Test if MCP endpoint responds
Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Get
```

**Expected Response:**
```json
{
  "name": "Digital Twin MCP Server",
  "status": "running"
}
```

**If fails:** Server isn't running or has errors. Check server logs.

#### Step 3: Verify mcp-remote Bridge

```powershell
# In a separate terminal, run:
npx -y mcp-remote http://localhost:3000/api/mcp
```

Should output:
```
MCP Remote Server
Proxying to: http://localhost:3000/api/mcp
Server running and ready for connections
```

**If fails:** Port might be in use or server unreachable.

#### Step 4: Check Claude Desktop Configuration

Open Claude Desktop → Settings → Developer → MCP Servers

Verify configuration syntax:
```json
{
  "mcpServers": {
    "digital-twin": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "http://localhost:3000/api/mcp"],
      "env": {
        "NODE_ENV": "production"
      }
    }
  }
}
```

Common mistakes:
- ❌ Missing comma between fields
- ❌ Wrong quote types (use `"` not `'`)
- ❌ Incorrect URL (must be `http://localhost:3000/api/mcp`)
- ❌ Typo in "mcpServers" (case-sensitive)

#### Step 5: Restart Claude Desktop

1. **Completely quit** Claude Desktop (not just close window)
2. **Wait 5 seconds**
3. **Reopen** Claude Desktop
4. **Check** if "digital-twin" appears in available servers

### Solution Checklist:

- [ ] Server running at http://localhost:3000
- [ ] MCP endpoint responds to GET requests
- [ ] mcp-remote bridge is active in separate terminal
- [ ] Configuration syntax is valid JSON
- [ ] Claude Desktop fully restarted
- [ ] No firewall blocking localhost connections

---

## 🚨 Issue 2: No Digital Twin Responses

### Symptoms:
- Claude responds but with generic information
- No personalized details from your profile
- "I don't have specific information about that"

### Diagnostic Steps:

#### Step 1: Test MCP Endpoint with POST

```powershell
# Test the query method
$body = @{
    jsonrpc = "2.0"
    method = "query"
    params = @{
        question = "What are my technical skills?"
    }
    id = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

**Expected Response:**
```json
{
  "jsonrpc": "2.0",
  "result": {
    "answer": "[Personalized response about your skills]",
    "relevantChunks": [...]
  },
  "id": 1
}
```

**If empty result:** Vector database issue or query problem.

#### Step 2: Check Environment Variables

```powershell
# Verify .env.local exists and has required variables
Get-Content C:\Users\User\Documents\mydigitaltwin\.env.local
```

**Must contain:**
```
UPSTASH_VECTOR_REST_URL=https://...
UPSTASH_VECTOR_REST_TOKEN=...
GROQ_API_KEY=gsk_...
```

**If missing:** Server can't connect to Upstash or Groq.

#### Step 3: Verify Data is Embedded

```powershell
# Re-run embedding script
cd C:\Users\User\Documents\digital-twin-workshop
.venv\Scripts\python.exe embed_digitaltwin.py
```

**Expected Output:**
```
✅ Successfully uploaded 14 content chunks!
```

**If 0 vectors:** Check `digitaltwin.json` has content chunks.

#### Step 4: Check Server Logs

Look at the terminal running `pnpm dev` for errors:

Common errors:
```
❌ Error: UPSTASH_VECTOR_REST_URL not found
❌ Error: GROQ_API_KEY invalid
❌ Error: Failed to query vectors
```

Fix:
- Verify environment variables are correct
- Check API keys are valid (not expired)
- Test Upstash connection separately

#### Step 5: Test with VS Code First

Before debugging Claude Desktop, test in VS Code:

```
@workspace Can you tell me about my technical skills using the digital twin MCP server?
```

If VS Code works but Claude Desktop doesn't:
- Issue is with Claude Desktop configuration
- Try alternative MCP configuration method

### Solution Checklist:

- [ ] MCP POST requests return personalized data
- [ ] Environment variables are configured correctly
- [ ] Vector database has 14+ embedded chunks
- [ ] No errors in server logs
- [ ] Test works in VS Code first
- [ ] Upstash and Groq APIs are accessible

---

## 🚨 Issue 3: Slow or Timeout Responses

### Symptoms:
- Claude takes very long to respond
- Timeout errors
- Incomplete responses

### Diagnostic Steps:

#### Step 1: Check Internet Connection

```powershell
# Test Upstash connectivity
Test-NetConnection -ComputerName upstash.io -Port 443

# Test Groq connectivity
Test-NetConnection -ComputerName api.groq.com -Port 443
```

Both should return `TcpTestSucceeded : True`.

#### Step 2: Monitor Response Times

Test MCP endpoint speed:

```powershell
Measure-Command {
    Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Get
}
```

**Expected:** < 1 second
**If > 5 seconds:** Performance issue with server or dependencies.

#### Step 3: Check API Rate Limits

Upstash Vector and Groq have rate limits:

**Upstash Vector:**
- Free tier: 10,000 requests/day
- Check usage in Upstash dashboard

**Groq:**
- Free tier: 30 requests/minute
- Check usage in Groq dashboard

If hitting limits:
- Wait for rate limit reset
- Upgrade to paid tier
- Implement caching

#### Step 4: Optimize Query Performance

Edit `app/actions.ts` to reduce vector search results:

```typescript
// Current: top_k=3
const results = await index.query({
  data: question,
  topK: 3,  // Reduce to 2 for faster responses
  includeMetadata: true,
});
```

#### Step 5: Increase Claude Desktop Timeout

In Claude Desktop MCP configuration:

```json
{
  "mcpServers": {
    "digital-twin": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "http://localhost:3000/api/mcp"],
      "env": {
        "NODE_ENV": "production"
      },
      "timeout": 60000  // Add 60-second timeout
    }
  }
}
```

### Solution Checklist:

- [ ] Internet connection is stable
- [ ] Upstash and Groq APIs are reachable
- [ ] Not hitting API rate limits
- [ ] Response times are reasonable (< 3s)
- [ ] Timeout increased in configuration
- [ ] Query parameters optimized

---

## 🚨 Issue 4: Connection Drops During Use

### Symptoms:
- Works initially but stops responding
- Need to restart frequently
- Intermittent failures

### Diagnostic Steps:

#### Step 1: Check if Server Crashed

Look at terminal running `pnpm dev`:

If you see errors or the process stopped:
```powershell
# Restart server
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev
```

#### Step 2: Verify mcp-remote Still Running

Check terminal running `mcp-remote`:

If not running:
```powershell
npx -y mcp-remote http://localhost:3000/api/mcp
```

#### Step 3: Check for Port Conflicts

```powershell
# See what's using port 3000
Get-NetTCPConnection -LocalPort 3000 -ErrorAction SilentlyContinue
```

If multiple processes:
- Kill conflicting processes
- Change Next.js port in `package.json`

#### Step 4: Monitor Memory Usage

```powershell
# Check Node.js memory usage
Get-Process -Name node | Select-Object ProcessName, @{Name="Memory(MB)";Expression={$_.WorkingSet / 1MB}}
```

If > 500 MB:
- Memory leak in server
- Restart server periodically
- Investigate memory leaks in code

#### Step 5: Enable Auto-Restart

Create `start-server.ps1`:

```powershell
# Auto-restart script
while ($true) {
    Write-Host "Starting MCP server..."
    Push-Location C:\Users\User\Documents\mydigitaltwin
    
    # Start server
    $process = Start-Process -FilePath "pnpm" -ArgumentList "dev" -PassThru -NoNewWindow
    
    # Wait for it to exit
    $process.WaitForExit()
    
    Write-Host "Server stopped. Restarting in 5 seconds..."
    Start-Sleep -Seconds 5
    
    Pop-Location
}
```

Run: `.\start-server.ps1`

### Solution Checklist:

- [ ] Server runs without crashing
- [ ] mcp-remote bridge stays active
- [ ] No port conflicts on 3000
- [ ] Memory usage is reasonable
- [ ] Auto-restart script in place (optional)
- [ ] Claude Desktop stays connected

---

## 🚨 Issue 5: Wrong Information Returned

### Symptoms:
- Responses don't match your profile
- Outdated information
- Generic responses instead of personalized

### Diagnostic Steps:

#### Step 1: Verify Profile Content

```powershell
# Check digitaltwin.json has your current info
Get-Content C:\Users\User\Documents\digital-twin-workshop\digitaltwin.json
```

Ensure it contains:
- Updated projects
- Current skills
- Recent experiences
- Salary/location info

#### Step 2: Re-embed Profile

```powershell
cd C:\Users\User\Documents\digital-twin-workshop
.venv\Scripts\python.exe embed_digitaltwin.py
```

**Critical:** This must complete successfully:
```
✅ Successfully uploaded 14 content chunks!
```

#### Step 3: Test Direct Query

```powershell
# Test query directly
cd C:\Users\User\Documents\digital-twin-workshop
.venv\Scripts\python.exe digitaltwin_rag.py
```

Ask: "What are my technical skills?"

If Python RAG works but MCP doesn't:
- Issue with MCP server implementation
- Check `app/actions.ts` logic

#### Step 4: Clear Vector Database (If Needed)

If you need to completely reset:

1. Go to Upstash Dashboard
2. Delete all vectors
3. Re-run embedding script
4. Restart MCP server

#### Step 5: Verify Query Method

Test the query action directly:

```powershell
# Test queryDigitalTwin action
$body = @{
    jsonrpc = "2.0"
    method = "query"
    params = @{
        question = "Tell me about my E-Portfolio RAG project"
    }
    id = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

Response should include specific project details.

### Solution Checklist:

- [ ] `digitaltwin.json` has current information
- [ ] Embedding script ran successfully (14 chunks)
- [ ] Python RAG returns correct information
- [ ] MCP query method returns personalized data
- [ ] No cached old responses
- [ ] Server restarted after profile updates

---

## 🔍 Debugging Workflow

### Step-by-Step Debugging Process:

```
1. Test Python RAG directly
   ├─ Works? → MCP server issue
   └─ Fails? → Profile or API issue

2. Test MCP endpoint (GET)
   ├─ Works? → Proceed
   └─ Fails? → Server not running

3. Test MCP endpoint (POST query)
   ├─ Works? → Claude Desktop config issue
   └─ Fails? → Server implementation issue

4. Test in VS Code
   ├─ Works? → Claude Desktop specific problem
   └─ Fails? → MCP integration issue

5. Test in Claude Desktop
   ├─ Works? → Success!
   └─ Fails? → Review all steps
```

---

## 📊 Diagnostic Commands Summary

```powershell
# Server status
Get-Process -Name node

# Test MCP endpoint
Invoke-RestMethod -Uri "http://localhost:3000/api/mcp"

# Check environment variables
Get-Content .env.local

# Test vector database
cd C:\Users\User\Documents\digital-twin-workshop
.venv\Scripts\python.exe digitaltwin_rag.py

# Re-embed profile
.venv\Scripts\python.exe embed_digitaltwin.py

# Restart server
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev

# Start bridge
npx -y mcp-remote http://localhost:3000/api/mcp
```

---

## 🆘 Still Not Working?

### Last Resort Checklist:

1. **Complete Clean Restart:**
   ```powershell
   # Stop all Node processes
   Get-Process -Name node | Stop-Process -Force
   
   # Restart everything
   cd C:\Users\User\Documents\mydigitaltwin
   pnpm dev
   
   # In new terminal:
   npx -y mcp-remote http://localhost:3000/api/mcp
   
   # Quit and restart Claude Desktop
   ```

2. **Verify Installation:**
   - Claude Desktop is latest version
   - Node.js is v18 or higher
   - pnpm is installed correctly

3. **Try Alternative Configuration:**
   Use HTTP direct connection instead of mcp-remote

4. **Test with Minimal Profile:**
   - Simplify `digitaltwin.json` to just 3 chunks
   - Re-embed and test
   - If works, gradually add more content

5. **Check Firewall/Antivirus:**
   - May be blocking localhost connections
   - Temporarily disable to test

---

## 📝 Getting Help

If still having issues, collect this information:

```
1. Server logs from pnpm dev terminal
2. mcp-remote output
3. Claude Desktop error messages
4. Results from diagnostic commands above
5. Your MCP configuration (remove API keys)
6. Node.js and pnpm versions
```

Post in relevant support channels with this diagnostic information.

---

**Remember:** Most issues are solved by:
1. ✅ Ensuring server is actually running
2. ✅ Restarting Claude Desktop after config changes
3. ✅ Verifying environment variables are correct
4. ✅ Re-embedding profile after updates

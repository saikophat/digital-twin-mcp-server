# Test MCP Server in Claude Desktop

## 🎯 Overview

Connect your digital twin MCP server to Claude Desktop for natural conversation-based interview preparation. This provides a more fluid interview simulation experience compared to VS Code.

---

## ✅ Prerequisites Checklist

Before starting, ensure:

- [x] MCP server is built and tested in VS Code
- [x] Environment variables are configured (`.env.local`)
- [x] Digital twin profile is embedded in Upstash Vector
- [ ] Node.js and npm/pnpm are installed
- [ ] Claude Desktop is installed
- [ ] MCP server is currently running

---

## 🚀 Step 1: Verify MCP Server Status

### Start Your MCP Server

```powershell
# Navigate to your MCP project
cd C:\Users\User\Documents\mydigitaltwin

# Start the development server
pnpm dev
```

**Expected Output:**
```
✓ Ready in XXXms
- Local:   http://localhost:3000
- Network: http://192.168.X.X:3000
```

### Verify Server is Accessible

Option 1 - Browser Test:
```powershell
# Open test client in browser
Start-Process "C:\Users\User\Documents\mydigitaltwin\test-client.html"
```

Option 2 - Direct API Test:
```powershell
# Test GET endpoint
Invoke-RestMethod -Uri "http://localhost:3000/api/mcp" -Method Get
```

**Should Return:**
```json
{
  "name": "Digital Twin MCP Server",
  "version": "1.0.0",
  "status": "running",
  "description": "RAG-powered digital twin for interview preparation"
}
```

---

## 🌉 Step 2: Connect Claude Desktop using MCP Remote

### Install and Run mcp-remote

Open a **NEW PowerShell window** (keep your server running in the first window):

```powershell
# Run mcp-remote to create bridge
npx -y mcp-remote http://localhost:3000/api/mcp
```

**What This Does:**
1. ✅ Installs `mcp-remote` package (if needed)
2. ✅ Creates a bridge between Claude Desktop and your local server
3. ✅ Provides a connection URL for Claude Desktop
4. ✅ Keeps running to maintain the connection

**Expected Output:**
```
MCP Remote Server
Proxying to: http://localhost:3000/api/mcp
Server running and ready for connections
```

### ⚠️ Important Notes:

- **Keep this terminal window open** while using Claude Desktop
- If you close it, Claude Desktop will lose connection to your MCP server
- You'll need to restart this command if your server restarts

---

## ⚙️ Step 3: Configure Claude Desktop

### Method 1: Using npx Command (Recommended)

1. **Open Claude Desktop**
2. **Go to Settings** → Developer → MCP Servers
3. **Add this configuration:**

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

### Method 2: Direct Connection (Alternative)

If Method 1 doesn't work, try:

```json
{
  "mcpServers": {
    "digital-twin-local": {
      "command": "node",
      "args": [
        "-e",
        "const http = require('http'); http.get('http://localhost:3000/api/mcp');"
      ]
    }
  }
}
```

### Apply Configuration

1. **Save** the configuration
2. **Restart Claude Desktop** completely (quit and reopen)
3. **Verify connection** - Look for "digital-twin" in available tools/servers

---

## 🧪 Step 4: Test Digital Twin in Claude Desktop

### Initial Test Queries

Try these queries in Claude Desktop to verify the connection:

#### Query 1: Work Experience
```
Can you tell me about my work experience?
```

**Expected:** Claude should access your digital twin data and describe your work history in first person.

#### Query 2: Technical Skills
```
What are my key technical skills and expertise areas?
```

**Expected:** Detailed list of your programming languages, frameworks, and proficiency levels.

#### Query 3: Project Details
```
Describe a challenging project I worked on and how I approached it.
```

**Expected:** STAR-format story from your profile with specific details.

#### Query 4: Salary Information
```
What salary range should I expect for my experience level?
```

**Expected:** Your salary expectations and location preferences from profile.

#### Query 5: Interview Preparation
```
Help me prepare for a technical interview for a full-stack developer role.
```

**Expected:** Personalized interview prep based on your actual skills and experience.

### Verification Checklist

- [ ] Claude responds with personalized information
- [ ] Information matches your `digitaltwin.json` content
- [ ] Claude speaks in first person about your experience
- [ ] Responses include specific projects, skills, and achievements
- [ ] No generic/placeholder responses

---

## 💬 Step 5: Practice Interview Scenarios

### Scenario 1: Behavioral Interview Practice

```
Claude, I have an interview tomorrow. Can you ask me behavioral questions 
based on my background and help me structure my answers using the STAR method?
```

**What Happens:**
- Claude will ask questions relevant to YOUR experience
- Provides coaching on STAR format
- Gives feedback on your answers
- Suggests improvements based on your actual projects

### Scenario 2: Technical Deep Dive

```
Based on my technical experience, what are the most likely technical 
questions I'll face for a senior developer role? Help me prepare detailed answers.
```

**What Happens:**
- Questions tailored to your tech stack
- Covers your known technologies
- Identifies knowledge gaps
- Provides practice questions with solutions

### Scenario 3: Salary Negotiation Practice

```
Given my experience and location preferences, help me prepare for salary 
negotiations. What's a reasonable range to request?
```

**What Happens:**
- Uses your actual experience level
- Considers your location preferences
- Provides negotiation strategies
- Helps frame your value proposition

### Scenario 4: Company-Specific Positioning

```
I'm interviewing at [Company Name] for [Role Title]. Based on my profile, 
how should I position myself for this specific opportunity?
```

**What Happens:**
- Analyzes fit between your skills and role
- Suggests talking points
- Identifies relevant projects to highlight
- Recommends questions to ask

### Scenario 5: Mock Interview

```
Can you conduct a full mock interview for me as a technical recruiter? 
Use my profile to assess my fit for a full-stack JavaScript developer role.
```

**What Happens:**
- Conducts realistic interview simulation
- Asks follow-up questions
- Provides assessment and feedback
- Identifies improvement areas

---

## 🎓 Advantages of Claude Desktop

### Natural Conversation Flow
- More human-like back-and-forth dialogue
- Better follow-up questions
- Contextual understanding across multiple messages
- Less rigid than structured prompts

### Extended Context
- Longer conversation memory
- Can reference earlier discussion points
- Better for complex, multi-stage interviews
- Maintains character throughout session

### Interview Coaching
- Real-time feedback on answers
- Suggests improvements naturally
- Adapts questioning based on your responses
- More realistic interviewer behavior

### Flexibility
- Can switch between roles (interviewer, coach, advisor)
- Handles tangential questions smoothly
- Adapts to your learning style
- Less formal than VS Code prompts

---

## 📊 Usage Tips

### Best Practices

1. **Start Fresh for Each Session**
   - New conversation for each interview practice
   - Prevents answer contamination
   - Simulates real interview independence

2. **Be Specific with Requests**
   - "Mock technical interview for React developer role"
   - "Behavioral questions about leadership"
   - Better than vague "help me prepare"

3. **Ask for Feedback**
   - Request assessment after answering
   - Ask how to improve specific answers
   - Get scoring on response quality

4. **Use Different Personas**
   - "Act as a technical interviewer"
   - "Be a friendly HR recruiter"
   - "You're the hiring manager"

5. **Iterate and Improve**
   - Practice same questions multiple times
   - Refine answers based on feedback
   - Track improvement over sessions

### Example Session Flow

```
You: "I have an interview for a Next.js developer role tomorrow. 
Can you conduct a technical interview based on my actual experience?"

Claude: [Accesses your profile via MCP]
"Great! I can see you have experience with Next.js 15, React, and TypeScript. 
Let's start with some questions about your background..."

[Interview proceeds naturally with personalized questions]

You: "How did I do? What should I improve?"

Claude: [Provides detailed feedback]
"Your answer about the RAG application project was strong. However, I'd 
suggest adding more specific metrics about performance improvements..."
```

---

## 🔄 Keeping Server Active

### For Extended Practice Sessions

Your MCP server needs to stay running during Claude Desktop use:

**Terminal Window 1** (Server):
```powershell
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev
# Keep this running
```

**Terminal Window 2** (Bridge):
```powershell
npx -y mcp-remote http://localhost:3000/api/mcp
# Keep this running too
```

### Auto-Restart on Crash

Create a restart script:

```powershell
# save as: start-mcp-server.ps1
while ($true) {
    cd C:\Users\User\Documents\mydigitaltwin
    pnpm dev
    Start-Sleep -Seconds 5
    Write-Host "Server crashed, restarting..."
}
```

---

## ✅ Success Indicators

You'll know it's working when:

- ✅ Claude responds with YOUR specific information
- ✅ Projects and skills match your profile exactly
- ✅ Claude speaks in first person ("I worked on...", "My skills include...")
- ✅ No generic career advice - all personalized
- ✅ Responses reference specific companies, technologies from your profile
- ✅ Salary and location info matches what you configured

---

## 🆘 If Something's Not Working

See `CLAUDE_DESKTOP_TROUBLESHOOTING.md` for detailed debugging steps.

Quick checks:
1. Is `pnpm dev` still running? Check Terminal Window 1
2. Is `mcp-remote` still running? Check Terminal Window 2
3. Did you restart Claude Desktop after configuration?
4. Test the server directly: open `test-client.html`

---

**Next:** Practice interview scenarios and compare the experience with VS Code!

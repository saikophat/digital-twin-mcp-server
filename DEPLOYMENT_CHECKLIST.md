# ✅ Vercel Deployment Checklist

Complete this checklist to deploy your Digital Twin MCP Server to Vercel.

---

## 📋 Pre-Deployment (Local)

### Build & Test
- [ ] **Build test passes:** `pnpm build` completes without errors
- [ ] **TypeScript compiles:** No type errors in terminal
- [ ] **Lint passes:** `pnpm lint` shows 0 errors
- [ ] **Local server runs:** `pnpm dev` works at `http://localhost:3000`
- [ ] **MCP endpoint responds:** Test `/api/mcp` with GET request

### Environment Configuration
- [ ] **`.env.local` exists** with all required variables
- [ ] **`UPSTASH_VECTOR_REST_URL`** configured
- [ ] **`UPSTASH_VECTOR_REST_TOKEN`** configured
- [ ] **`GROQ_API_KEY`** configured
- [ ] **Digital twin profile embedded:** 14 vectors in Upstash Vector

### Files & Structure
- [ ] **`.gitignore` exists** (protects `.env.local`)
- [ ] **`package.json`** has correct dependencies
- [ ] **`app/actions.ts`** server actions implemented
- [ ] **`app/api/mcp/route.ts`** MCP endpoint implemented
- [ ] **Documentation files** created (guides, README, etc.)

---

## 🔧 Git & GitHub Setup

### Initialize Git (if not done)
```powershell
cd C:\Users\User\Documents\mydigitaltwin
git init
git status
```

- [ ] **Git initialized** in project directory
- [ ] **Git status** shows untracked files (not `.env.local`)

### Create GitHub Repository
1. Go to: https://github.com/new
2. Repository name: `digital-twin-mcp-server`
3. Visibility: Public or Private
4. **DON'T** initialize with README/license

- [ ] **GitHub repository created**
- [ ] **Repository URL copied** (e.g., `https://github.com/USERNAME/digital-twin-mcp-server.git`)

### First Commit & Push
```powershell
git add .
git commit -m "Initial commit: Digital Twin MCP Server for interview preparation"
git remote add origin https://github.com/YOUR_USERNAME/digital-twin-mcp-server.git
git branch -M main
git push -u origin main
```

- [ ] **Files staged** with `git add .`
- [ ] **Initial commit** created
- [ ] **Remote origin** added
- [ ] **Main branch** set
- [ ] **Code pushed to GitHub**
- [ ] **GitHub shows all files** (verify `.env.local` is **NOT** uploaded)

---

## 🌐 Vercel Account & Setup

### Create Account
- [ ] **Vercel account created** at https://vercel.com
- [ ] **Signed up with GitHub** (recommended)
- [ ] **GitHub authorized** for Vercel access
- [ ] **Dashboard accessible**

### Import Project
- [ ] **"Add New Project"** clicked in Vercel Dashboard
- [ ] **"Import Git Repository"** selected
- [ ] **GitHub repository** found and imported
- [ ] **Framework detected** as Next.js

---

## ⚙️ Vercel Configuration

### Build Settings (Auto-Detected)
Verify these are correct:
- [ ] **Framework Preset:** Next.js
- [ ] **Root Directory:** `./`
- [ ] **Build Command:** `pnpm build`
- [ ] **Output Directory:** `.next`
- [ ] **Install Command:** `pnpm install`
- [ ] **Node.js Version:** 18.x or higher

### Environment Variables
Add all three variables in Vercel project settings:

#### Variable 1: UPSTASH_VECTOR_REST_URL
- [ ] **Name:** `UPSTASH_VECTOR_REST_URL`
- [ ] **Value:** Copied from `.env.local`
- [ ] **Environment:** Production ✓ Preview ✓ Development ✓

#### Variable 2: UPSTASH_VECTOR_REST_TOKEN
- [ ] **Name:** `UPSTASH_VECTOR_REST_TOKEN`
- [ ] **Value:** Copied from `.env.local`
- [ ] **Environment:** Production ✓ Preview ✓ Development ✓

#### Variable 3: GROQ_API_KEY
- [ ] **Name:** `GROQ_API_KEY`
- [ ] **Value:** Copied from `.env.local`
- [ ] **Environment:** Production ✓ Preview ✓ Development ✓

**Verification:**
```powershell
# View your local environment variables
Get-Content C:\Users\User\Documents\mydigitaltwin\.env.local
```

- [ ] **All three variables added** to Vercel
- [ ] **Values match** `.env.local` exactly
- [ ] **All environments enabled** (Production, Preview, Development)

---

## 🚀 Deployment

### Deploy to Production
- [ ] **"Deploy" button clicked** in Vercel
- [ ] **Build started** (watch deployment logs)
- [ ] **Dependencies installed** (`pnpm install`)
- [ ] **Build completed** (`pnpm build`)
- [ ] **Deployment succeeded** (no errors)
- [ ] **Domain assigned** (e.g., `https://digital-twin-mcp-server.vercel.app`)

### Deployment Logs Review
Check for these success indicators:
- [ ] ✅ Cloned repository
- [ ] ✅ Installed dependencies
- [ ] ✅ Build completed successfully
- [ ] ✅ Deployment completed
- [ ] ✅ Assigned domain

---

## 🧪 Production Testing

### Copy Production URL
Example: `https://digital-twin-mcp-server.vercel.app`

- [ ] **Production URL copied** from Vercel Dashboard

### Test 1: GET Request
```powershell
Invoke-RestMethod -Uri "https://YOUR-PROJECT.vercel.app/api/mcp" -Method Get
```

**Expected Response:**
```json
{
  "name": "Digital Twin MCP Server",
  "version": "1.0.0",
  "status": "running"
}
```

- [ ] **GET request succeeds**
- [ ] **JSON response received**

### Test 2: Ping Method (POST)
```powershell
$body = @{
    jsonrpc = "2.0"
    method = "ping"
    id = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://YOUR-PROJECT.vercel.app/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

**Expected Response:**
```json
{
  "jsonrpc": "2.0",
  "result": {
    "status": "pong",
    "timestamp": "..."
  },
  "id": 1
}
```

- [ ] **POST request succeeds**
- [ ] **"pong" response received**

### Test 3: Query Method (POST)
```powershell
$body = @{
    jsonrpc = "2.0"
    method = "query"
    params = @{
        question = "What are my technical skills?"
    }
    id = 2
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://YOUR-PROJECT.vercel.app/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

**Expected Response:**
```json
{
  "jsonrpc": "2.0",
  "result": {
    "answer": "...",
    "relevantChunks": [...]
  },
  "id": 2
}
```

- [ ] **Query succeeds**
- [ ] **Personalized data returned** from digital twin profile
- [ ] **Response time < 10 seconds**

### Test 4: Health Check
```powershell
$body = @{
    jsonrpc = "2.0"
    method = "health"
    id = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://YOUR-PROJECT.vercel.app/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

**Expected Response:**
```json
{
  "jsonrpc": "2.0",
  "result": {
    "status": "healthy",
    "upstashConnected": true,
    "groqConnected": true
  },
  "id": 3
}
```

- [ ] **Health check passes**
- [ ] **Upstash connected:** `true`
- [ ] **Groq connected:** `true`

---

## 🔄 Client Configuration Updates

### Claude Desktop Configuration

**File:** `%APPDATA%\Claude\claude_desktop_config.json`

**Update to production URL:**
```json
{
  "mcpServers": {
    "digital-twin-production": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://YOUR-PROJECT.vercel.app/api/mcp"],
      "env": {
        "NODE_ENV": "production"
      }
    }
  }
}
```

- [ ] **Claude Desktop config updated** with production URL
- [ ] **Claude Desktop restarted**
- [ ] **MCP server connected** (check Claude Desktop status)

### Test in Claude Desktop
Try this prompt:
```
Can you tell me about my work experience?
```

- [ ] **Claude Desktop test succeeds**
- [ ] **Personalized response** from digital twin
- [ ] **No local server needed**

---

### VS Code Configuration

**File:** `C:\Users\User\Documents\mydigitaltwin\.vscode\mcp.json`

**Update to production URL:**
```json
{
  "servers": {
    "digital-twin-production": {
      "type": "http",
      "url": "https://YOUR-PROJECT.vercel.app/api/mcp",
      "timeout": 30000,
      "description": "Production Digital Twin RAG MCP Server"
    }
  }
}
```

- [ ] **VS Code mcp.json updated** with production URL
- [ ] **VS Code reloaded** (restart if needed)

### Test in VS Code
Try this prompt:
```
@workspace Using the digital twin MCP server, what are my technical skills?
```

- [ ] **VS Code test succeeds**
- [ ] **GitHub Copilot uses production MCP server**
- [ ] **Personalized response** received

---

## ✅ Final Verification

### Production Status
- [ ] **Vercel shows "Deployment completed successfully"**
- [ ] **No errors** in Vercel deployment logs
- [ ] **All tests pass** (GET, ping, query, health)
- [ ] **Response times acceptable** (< 10 seconds)

### Security
- [ ] **`.env.local` NOT in GitHub** (check GitHub repository)
- [ ] **Environment variables secure** in Vercel
- [ ] **No API keys exposed** in client code

### Access & Integration
- [ ] **Claude Desktop connected** to production URL
- [ ] **VS Code configured** with production URL
- [ ] **Both clients working** without local server

### Documentation
- [ ] **VERCEL_DEPLOYMENT_GUIDE.md** reviewed
- [ ] **Production URL documented** in README files
- [ ] **Team/mentors informed** of production access

---

## 🎉 Deployment Complete!

### Your Deployed URLs

**Homepage:**
```
https://YOUR-PROJECT.vercel.app
```

**MCP Endpoint:**
```
https://YOUR-PROJECT.vercel.app/api/mcp
```

**GitHub Repository:**
```
https://github.com/YOUR_USERNAME/digital-twin-mcp-server
```

### What You Can Do Now

- ✅ **Access from anywhere:** No need for local server
- ✅ **24/7 availability:** Always-on production server
- ✅ **Practice interviews:** Use Claude Desktop with job postings
- ✅ **Continuous deployment:** Push to GitHub → Auto-deploy to Vercel
- ✅ **Share with mentors:** Give them your production URL

---

## 🔄 Continuous Deployment

### Auto-Deployment Workflow

1. **Make changes** to code locally
2. **Test locally** with `pnpm dev`
3. **Commit & push** to GitHub: `git push origin main`
4. **Vercel auto-deploys** (watch in Dashboard)
5. **Test production** after deployment

### Update Profile Data

```powershell
# 1. Update digitaltwin.json
code C:\Users\User\Documents\digital-twin-workshop\digitaltwin.json

# 2. Re-embed vectors
cd C:\Users\User\Documents\digital-twin-workshop
.venv\Scripts\python.exe embed_digitaltwin.py

# 3. Push changes (auto-deploys)
cd C:\Users\User\Documents\mydigitaltwin
git add .
git commit -m "Updated profile: Added new project experience"
git push origin main
```

- [ ] **Understand auto-deployment workflow**
- [ ] **Know how to update profile data**
- [ ] **Can monitor deployments in Vercel Dashboard**

---

## 🆘 Troubleshooting

### Build Fails
- Check Vercel logs for specific errors
- Ensure `pnpm build` succeeds locally first
- Verify Node.js version compatibility

### Environment Variables Not Working
- Go to Vercel → Project → Settings → Environment Variables
- Verify all three variables are set correctly
- Redeploy after updating variables

### 500 Internal Server Error
- Check Vercel Function Logs
- Verify API keys are correct
- Test in local development first

### Slow Response Times
- Check Upstash/Groq API rate limits
- Monitor Vercel Function execution time
- Consider optimizing vector search queries

---

**🎓 Ready for Production! Your digital twin is now live and accessible 24/7!**

*For detailed help, see `VERCEL_DEPLOYMENT_GUIDE.md`*

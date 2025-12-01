# 🚀 Deploy MCP Server to Vercel

## Complete Deployment Guide for Production Access

Deploy your digital twin MCP server to Vercel for reliable, 24/7 access from anywhere. This guide walks through the complete deployment process.

---

## ✅ Prerequisites

Before deploying, ensure:

- [x] MCP server builds successfully locally
- [x] Environment variables are configured (`.env.local`)
- [x] Digital twin profile is embedded in Upstash Vector
- [ ] GitHub account created
- [ ] Vercel account created
- [ ] Git initialized in project

---

## 📋 Quick Deployment Steps

1. ✅ **Build test** - Verify project builds
2. 🔧 **Git setup** - Initialize repository
3. 📤 **GitHub push** - Create and push to repository
4. 🌐 **Vercel import** - Connect GitHub to Vercel
5. ⚙️ **Environment variables** - Configure API keys
6. 🚀 **Deploy** - Launch to production
7. 🧪 **Test** - Verify live server
8. 🔄 **Update configs** - Point clients to production

---

## 🛠️ Step 1: Pre-Deployment Build Test

### Verify Build Success

```powershell
cd C:\Users\User\Documents\mydigitaltwin

# Install dependencies
pnpm install

# Run production build
pnpm build
```

### Expected Output:

```
✓ Compiled successfully
✓ Creating an optimized production build
✓ Generating static pages (5/5)
✓ Finalizing page optimization

Route (app)
┌ ○ /
└ ƒ /api/mcp
```

### If Build Fails:

- Check TypeScript errors
- Verify all imports are correct
- Ensure environment variables are in `.env.local`
- Fix any linting errors

---

## 📦 Step 2: Create GitHub Repository

### Initialize Git (if not done)

```powershell
cd C:\Users\User\Documents\mydigitaltwin

# Initialize git
git init

# Check status
git status
```

### Create .gitignore

Ensure you have a `.gitignore` file (see `.gitignore` section below).

### Commit Your Code

```powershell
# Add all files
git add .

# Commit
git commit -m "Initial commit: Digital Twin MCP Server for interview preparation"
```

### Create GitHub Repository

1. **Go to:** https://github.com/new
2. **Repository name:** `digital-twin-mcp-server`
3. **Description:** "Digital Twin MCP Server for AI-powered interview preparation"
4. **Visibility:** Public or Private (your choice)
5. **DON'T** initialize with README, .gitignore, or license
6. **Click:** "Create repository"

### Push to GitHub

```powershell
# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/digital-twin-mcp-server.git

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

### Verify Upload

- Visit your GitHub repository
- Ensure all files are uploaded
- Check that `.env.local` is **NOT** uploaded (should be in .gitignore)

---

## 🌐 Step 3: Access Vercel Dashboard

### Create Vercel Account

1. **Go to:** https://vercel.com
2. **Click:** "Sign Up"
3. **Choose:** "Continue with GitHub" (recommended)
4. **Authorize:** Vercel to access your GitHub repositories
5. **Complete:** Profile setup

### Vercel Dashboard Overview

- **Projects:** Your deployed applications
- **Teams:** Collaboration features (use "Personal" for this)
- **Settings:** Account configuration
- **Add New Project:** Main deployment button

---

## 📤 Step 4: Import GitHub Repository to Vercel

### Import Process

1. **In Vercel Dashboard:** Click "Add New..." → "Project"
2. **Click:** "Import Git Repository"
3. **Choose:** "GitHub" as Git provider
4. **Find:** Your `digital-twin-mcp-server` repository
5. **Click:** "Import" next to the repository

### Project Configuration (Auto-Detected)

Vercel should automatically detect:

- **Framework Preset:** Next.js
- **Root Directory:** `./`
- **Build Command:** `pnpm build`
- **Output Directory:** `.next`
- **Install Command:** `pnpm install`
- **Node.js Version:** 18.x or higher

### ⚠️ IMPORTANT: Don't Click Deploy Yet!

Click **"Configure Project"** to set environment variables first.

---

## ⚙️ Step 5: Configure Environment Variables

### Add Environment Variables in Vercel

In the project configuration, scroll to **"Environment Variables"** section.

### Required Variables

Add these **three** variables one by one:

#### 1. UPSTASH_VECTOR_REST_URL

```
Name: UPSTASH_VECTOR_REST_URL
Value: [Copy from your .env.local file]
Environment: Production ✓ Preview ✓ Development ✓
```

#### 2. UPSTASH_VECTOR_REST_TOKEN

```
Name: UPSTASH_VECTOR_REST_TOKEN
Value: [Copy from your .env.local file]
Environment: Production ✓ Preview ✓ Development ✓
```

#### 3. GROQ_API_KEY

```
Name: GROQ_API_KEY
Value: [Copy from your .env.local file]
Environment: Production ✓ Preview ✓ Development ✓
```

### How to Copy Values

```powershell
# View your .env.local file
Get-Content C:\Users\User\Documents\mydigitaltwin\.env.local
```

Copy each value exactly as shown (no quotes needed in Vercel).

### Security Notes

- ✅ **Never** commit `.env.local` to GitHub
- ✅ Use Vercel's environment variables for secure storage
- ✅ Each variable should be added to **all three** environments
- ✅ Values are encrypted by Vercel

---

## 🚀 Step 6: Deploy to Vercel

### Start Deployment

1. **After adding all environment variables:** Click "Deploy"
2. **Watch the deployment process:**
   - Cloning repository from GitHub
   - Installing dependencies (`pnpm install`)
   - Building project (`pnpm build`)
   - Deploying to Vercel CDN

### Deployment Timeline

- **Building:** 2-4 minutes
- **Deploying:** 30-60 seconds
- **DNS Propagation:** Immediate

### Success Indicators

Look for these in the deployment logs:

```
✅ Cloned repository
✅ Installed dependencies
✅ Build completed successfully
✅ Deployment completed
✅ Assigned domain
```

### Your Live URL

After deployment completes, you'll get a URL like:

```
https://digital-twin-mcp-server.vercel.app
```

**Your MCP endpoint will be:**

```
https://digital-twin-mcp-server.vercel.app/api/mcp
```

---

## 🧪 Step 7: Test Live MCP Server

### Test in PowerShell

```powershell
# Test GET request (replace with your actual Vercel URL)
Invoke-RestMethod -Uri "https://digital-twin-mcp-server.vercel.app/api/mcp" -Method Get
```

**Expected Response:**

```json
{
  "name": "Digital Twin MCP Server",
  "version": "1.0.0",
  "status": "running",
  "description": "RAG-powered digital twin for interview preparation"
}
```

### Test POST Request (Ping)

```powershell
$body = @{
    jsonrpc = "2.0"
    method = "ping"
    id = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://digital-twin-mcp-server.vercel.app/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

**Expected Response:**

```json
{
  "jsonrpc": "2.0",
  "result": {
    "status": "pong",
    "timestamp": "2025-11-18T..."
  },
  "id": 1
}
```

### Test Query Method

```powershell
$body = @{
    jsonrpc = "2.0"
    method = "query"
    params = @{
        question = "What are my technical skills?"
    }
    id = 2
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://digital-twin-mcp-server.vercel.app/api/mcp" -Method Post -Body $body -ContentType "application/json"
```

**Expected:** Personalized response from your digital twin profile.

### Test in Browser

Visit: `https://your-project-name.vercel.app`

Should show your Next.js application homepage.

---

## 🔄 Step 8: Update Claude Desktop Configuration

### Update MCP Configuration

Open Claude Desktop → Settings → Developer → MCP Servers

**Replace localhost with production URL:**

```json
{
  "mcpServers": {
    "digital-twin-production": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://digital-twin-mcp-server.vercel.app/api/mcp"],
      "env": {
        "NODE_ENV": "production"
      }
    }
  }
}
```

### Restart Claude Desktop

1. **Completely quit** Claude Desktop
2. **Reopen** Claude Desktop
3. **Verify** "digital-twin-production" server is connected

### Test in Claude Desktop

```
Can you tell me about my work experience?
```

**Expected:** Personalized response from your profile (no local server needed!).

### Benefits of Production Deployment

- ✅ No need to run local development server
- ✅ Accessible from any device/location
- ✅ Reliable uptime and performance
- ✅ Automatic HTTPS security
- ✅ Global CDN for fast responses

---

## 💻 Step 9: Update VS Code MCP Configuration

### Update .vscode/mcp.json

```json
{
  "servers": {
    "digital-twin-production": {
      "type": "http",
      "url": "https://digital-twin-mcp-server.vercel.app/api/mcp",
      "timeout": 30000,
      "description": "Production Digital Twin RAG MCP Server"
    }
  }
}
```

### Test in VS Code

```
@workspace Can you tell me about my work experience using the production digital twin MCP server?
```

**Expected:** Personalized response from production server.

### Keep Both Configurations

You can keep both local and production configurations:

```json
{
  "servers": {
    "digital-twin-local": {
      "type": "http",
      "url": "http://localhost:3000/api/mcp",
      "timeout": 30000,
      "description": "Local Development Server"
    },
    "digital-twin-production": {
      "type": "http",
      "url": "https://digital-twin-mcp-server.vercel.app/api/mcp",
      "timeout": 30000,
      "description": "Production Server"
    }
  }
}
```

---

## ✅ Step 10: Deployment Verification Checklist

### Deployment Status

- [ ] Vercel shows "Deployment completed successfully"
- [ ] Live URL is accessible in browser
- [ ] No build or runtime errors in Vercel logs
- [ ] Domain assigned (e.g., `your-project.vercel.app`)

### MCP Endpoint Testing

- [ ] `/api/mcp` GET request returns server info
- [ ] POST `ping` method returns "pong"
- [ ] POST `query` method returns personalized data
- [ ] POST `health` method returns environment status
- [ ] POST `capabilities` method lists all methods

### Environment Variables

- [ ] All three API keys configured in Vercel
- [ ] Variables applied to Production environment
- [ ] No sensitive data exposed in client code
- [ ] Test queries return personalized information

### Client Integration

- [ ] Claude Desktop connects to production URL
- [ ] VS Code GitHub Copilot accesses MCP server
- [ ] Digital twin responses are accurate
- [ ] No authentication or CORS errors

### Performance & Reliability

- [ ] Response times under 5 seconds
- [ ] Upstash Vector database connections working
- [ ] Groq API calls completing successfully
- [ ] No timeout errors

### 🎉 Success!

Your digital twin MCP server is now:
- ✅ Deployed to Vercel
- ✅ Accessible 24/7 from anywhere
- ✅ Secured with HTTPS
- ✅ Using production environment variables
- ✅ Ready for interview preparation!

---

## 🔄 Step 11: Continuous Deployment Setup

### How Automatic Deployment Works

Vercel automatically redeploys when you push to GitHub:

1. **You push** code changes to GitHub
2. **Vercel detects** the changes
3. **Builds** new version automatically
4. **Deploys** with zero downtime
5. **Updates** live server

### Making Updates Workflow

```powershell
cd C:\Users\User\Documents\mydigitaltwin

# Make changes to your code
# (e.g., update digitaltwin.json, modify actions.ts)

# Test locally first
pnpm dev
# Test your changes at http://localhost:3000

# If tests pass, commit and push
git add .
git commit -m "Updated digital twin profile with new projects"
git push origin main

# Vercel automatically deploys the changes
```

### Monitor Deployments

1. **Go to:** Vercel Dashboard
2. **Select:** Your project
3. **View:** Deployment logs in real-time
4. **Check:** Build status and errors

### Update Profile Data

When you update `digitaltwin.json`:

```powershell
# 1. Update digitaltwin.json in Python project
code C:\Users\User\Documents\digital-twin-workshop\digitaltwin.json

# 2. Re-embed vectors
cd C:\Users\User\Documents\digital-twin-workshop
.venv\Scripts\python.exe embed_digitaltwin.py

# 3. Update Next.js project (if needed)
cd C:\Users\User\Documents\mydigitaltwin

# 4. Push changes (triggers auto-deployment)
git add .
git commit -m "Updated profile: Added new project experience"
git push origin main

# 5. Vercel automatically redeploys
```

### Best Practices

- ✅ Always test changes locally before pushing
- ✅ Use descriptive commit messages
- ✅ Monitor Vercel deployment logs for errors
- ✅ Test production endpoint after each deployment
- ✅ Keep environment variables synchronized
- ✅ Use Git branches for major changes

---

## 🆘 Troubleshooting

### Build Fails on Vercel

**Problem:** Build errors in Vercel deployment

**Solution:**
1. Check Vercel build logs for specific errors
2. Ensure local `pnpm build` succeeds first
3. Verify all dependencies are in `package.json`
4. Check Node.js version compatibility

### Environment Variables Not Working

**Problem:** MCP server can't connect to Upstash/Groq

**Solution:**
1. Go to Vercel Dashboard → Your Project → Settings → Environment Variables
2. Verify all three variables are set
3. Check values match your `.env.local` exactly
4. Ensure variables are enabled for "Production"
5. Redeploy after adding/updating variables

### 500 Internal Server Error

**Problem:** Server error on production

**Solution:**
1. Check Vercel Function Logs (Dashboard → Project → Logs)
2. Look for API connection errors (Upstash/Groq)
3. Verify environment variables are correct
4. Test API keys in local development first

### Slow Response Times

**Problem:** Queries take > 10 seconds

**Solution:**
1. Optimize vector search (reduce `topK` value)
2. Check Upstash/Groq API rate limits
3. Monitor Vercel Function execution time
4. Consider upgrading Vercel plan if needed

### CORS Errors

**Problem:** Browser can't access MCP endpoint

**Solution:**
Already handled in `app/api/mcp/route.ts` with proper headers. If issues persist, check Vercel configuration.

---

## 📊 Deployment Summary

### What You Deployed

- **Application:** Next.js 16 MCP Server
- **Runtime:** Node.js 18+
- **Framework:** Next.js App Router with Server Actions
- **Database:** Upstash Vector (cloud-hosted)
- **AI Provider:** Groq (cloud API)
- **Hosting:** Vercel (global CDN)

### Your URLs

- **Homepage:** `https://your-project.vercel.app`
- **MCP Endpoint:** `https://your-project.vercel.app/api/mcp`
- **GitHub Repo:** `https://github.com/YOUR_USERNAME/digital-twin-mcp-server`

### Access From Anywhere

You can now access your digital twin from:
- ✅ Claude Desktop (any computer)
- ✅ VS Code (any computer with GitHub Copilot)
- ✅ Any API client (curl, Postman, etc.)
- ✅ Web browsers
- ✅ Mobile devices (via Claude Desktop mobile app)

---

## 🎓 Next Steps

1. ✅ **Practice interviews** using Claude Desktop with production URL
2. ✅ **Share your MCP server** with mentors or career coaches
3. ✅ **Monitor usage** in Vercel analytics
4. ✅ **Update profile regularly** and auto-deploy changes
5. ✅ **Prepare for interviews** with 24/7 access to your digital twin

---

**Congratulations! Your digital twin MCP server is now live on Vercel! 🚀**

*For additional help, see `VERCEL_TROUBLESHOOTING.md`*

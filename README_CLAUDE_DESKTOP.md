# 🚀 Claude Desktop Quick Start

Your digital twin MCP server is ready for Claude Desktop integration!

---

## ⚡ 3-Step Quick Start

### Step 1: Start Your Server (1 minute)

```powershell
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev
```

**Wait for:** `✓ Ready in XXXms - Local: http://localhost:3000`

### Step 2: Create MCP Bridge (1 minute)

Open a **NEW terminal window** and run:

```powershell
npx -y mcp-remote http://localhost:3000/api/mcp
```

**Keep both terminals open** while using Claude Desktop!

### Step 3: Configure Claude Desktop (2 minutes)

1. Open **Claude Desktop**
2. Go to **Settings** → **Developer** → **MCP Servers**
3. Add this configuration:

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

4. **Save** and **Restart Claude Desktop** completely

---

## ✅ Test It!

In Claude Desktop, try:

```
Can you tell me about my work experience and technical skills?
```

You should get personalized information from your digital twin profile!

---

## 📚 Detailed Guides Available

- **`CLAUDE_DESKTOP_SETUP.md`** - Complete setup instructions
- **`CLAUDE_DESKTOP_TROUBLESHOOTING.md`** - Fix any issues
- **`VS_CODE_VS_CLAUDE_COMPARISON.md`** - When to use which tool

---

## 🎯 Practice Interview Scenarios

Once connected, try these in Claude Desktop:

### Behavioral Interview
```
I have an interview tomorrow. Can you ask me behavioral questions 
based on my background and help me structure STAR format answers?
```

### Technical Interview
```
Based on my technical experience, what technical questions should 
I prepare for a full-stack developer role?
```

### Salary Negotiation
```
Help me prepare for salary negotiations. What range should I request 
based on my experience?
```

### Mock Interview
```
Conduct a complete mock interview for me using my profile. Be a 
senior technical recruiter and assess my fit for a Next.js role.
```

---

## 🔄 Keeping Server Running

You need **TWO terminal windows** open:

**Terminal 1 - Server:**
```powershell
cd C:\Users\User\Documents\mydigitaltwin
pnpm dev
```

**Terminal 2 - Bridge:**
```powershell
npx -y mcp-remote http://localhost:3000/api/mcp
```

Both must stay running while using Claude Desktop!

---

## 🆘 Quick Troubleshooting

### Claude Desktop doesn't respond with my info?

1. Check both terminals are still running
2. Verify server at: http://localhost:3000/api/mcp (open in browser)
3. Restart Claude Desktop after configuration
4. See `CLAUDE_DESKTOP_TROUBLESHOOTING.md` for details

### Generic responses instead of personalized?

1. Test in VS Code first: `@workspace What are my skills?`
2. If VS Code works but Claude Desktop doesn't → Configuration issue
3. If neither works → Re-run: `python embed_digitaltwin.py`

---

## 💡 Pro Tips

1. **New Chat for Each Interview Persona** - Start fresh conversations
2. **Be Specific** - "Mock interview for senior React developer role"
3. **Ask for Feedback** - "How can I improve that answer?"
4. **Use Both Tools** - VS Code for technical, Claude for behavioral
5. **Practice Regularly** - Weekly mock interviews build confidence

---

## 📈 Success Indicators

You'll know it's working when Claude:

- ✅ Responds with YOUR specific projects
- ✅ Mentions YOUR skills and technologies
- ✅ Speaks in first person about YOUR experience
- ✅ References YOUR salary expectations
- ✅ Provides personalized interview prep

---

## 🎓 Next Steps

1. ✅ Complete Claude Desktop setup
2. ✅ Test with sample queries
3. ✅ Practice behavioral interviews
4. ✅ Do mock technical interviews  
5. ✅ Compare with VS Code experience
6. ✅ Ready for real interviews!

---

**You're all set! Start practicing with Claude Desktop now! 🎉**

For detailed guides, see the three comprehensive markdown files in this folder.

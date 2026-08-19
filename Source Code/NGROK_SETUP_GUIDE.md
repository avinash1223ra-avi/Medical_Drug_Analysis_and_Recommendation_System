# 🌐 Ngrok Setup Guide - AI MediCare Pharmacy

## Make Your Project Accessible from Anywhere!

---

## 📋 Prerequisites

1. **Ngrok Account** (Free)
   - Sign up at: https://ngrok.com/
   - Get your authtoken from dashboard

2. **Ngrok Installed**
   - Download from: https://ngrok.com/download
   - Or install via package manager

---

## 🚀 Quick Setup (3 Steps)

### Step 1: Install Ngrok

**Option A: Download Executable (Recommended for Windows)**
```bash
# 1. Go to https://ngrok.com/download
# 2. Download ngrok for Windows
# 3. Extract ngrok.exe to a folder (e.g., C:\ngrok\)
# 4. Add to PATH or use full path
```

**Option B: Using Chocolatey (Windows)**
```bash
choco install ngrok
```

**Option C: Using Scoop (Windows)**
```bash
scoop install ngrok
```

### Step 2: Configure Ngrok with Your Authtoken

```bash
# Replace YOUR_AUTHTOKEN with your actual token from ngrok.com
ngrok config add-authtoken YOUR_AUTHTOKEN
```

### Step 3: Update Django Settings

Add ngrok domain to ALLOWED_HOSTS in settings.py

---

## 🔧 Configuration Steps

### 1. Get Your Ngrok Authtoken

1. Go to https://dashboard.ngrok.com/
2. Sign up or login
3. Copy your authtoken from the dashboard
4. Run: `ngrok config add-authtoken YOUR_TOKEN`

### 2. Update Django Settings

Open `Source Code/drug_analyzer/settings.py` and update:

```python
# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# Add ngrok domain to allowed hosts
ALLOWED_HOSTS = [
    'localhost',
    '127.0.0.1',
    '.ngrok-free.app',  # Allow all ngrok domains
    '.ngrok.io',        # Legacy ngrok domains
]

# CSRF trusted origins for ngrok
CSRF_TRUSTED_ORIGINS = [
    'https://*.ngrok-free.app',
    'https://*.ngrok.io',
]
```

### 3. Start Django Server

```bash
cd "Source Code"
python manage.py runserver 0.0.0.0:8000
```

**Important:** Use `0.0.0.0:8000` instead of `127.0.0.1:8000` to allow external connections!

### 4. Start Ngrok Tunnel

**Open a NEW terminal/command prompt** and run:

```bash
ngrok http 8000
```

Or with custom subdomain (requires paid plan):
```bash
ngrok http 8000 --subdomain=your-custom-name
```

---

## 📱 Using Ngrok

### After Starting Ngrok

You'll see output like this:

```
ngrok                                                                    

Session Status                online
Account                       Your Name (Plan: Free)
Version                       3.x.x
Region                        United States (us)
Latency                       -
Web Interface                 http://127.0.0.1:4040
Forwarding                    https://abc123.ngrok-free.app -> http://localhost:8000

Connections                   ttl     opn     rt1     rt5     p50     p90
                              0       0       0.00    0.00    0.00    0.00
```

### Your Public URLs

**Main URL:** `https://abc123.ngrok-free.app`

**Access your project:**
- Homepage: `https://abc123.ngrok-free.app/`
- Drug Analysis: `https://abc123.ngrok-free.app/drugs/analysis-system/`
- Upload Prescription: `https://abc123.ngrok-free.app/drugs/upload-prescription/`
- Admin Panel: `https://abc123.ngrok-free.app/admin-panel/login/`

### Ngrok Web Interface

Monitor traffic at: `http://127.0.0.1:4040`

Features:
- See all HTTP requests
- Inspect request/response details
- Replay requests
- View traffic statistics

---

## 🎯 Complete Workflow

### Terminal 1: Django Server
```bash
cd "Source Code"
python manage.py runserver 0.0.0.0:8000
```

### Terminal 2: Ngrok Tunnel
```bash
ngrok http 8000
```

### Share Your Project
1. Copy the ngrok URL (e.g., `https://abc123.ngrok-free.app`)
2. Share with anyone
3. They can access your project from anywhere!

---

## 🔒 Security Considerations

### For Development/Demo

**Current Setup (OK for demo):**
```python
DEBUG = True
ALLOWED_HOSTS = ['*']  # Allows all hosts
```

### For Production

**Recommended Setup:**
```python
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']
SECRET_KEY = 'use-environment-variable'
```

### Important Notes

1. **Never expose DEBUG=True in production**
2. **Use environment variables for secrets**
3. **Enable HTTPS only**
4. **Set up proper authentication**
5. **Use ngrok's authentication features**

---

## 🎨 Ngrok Features

### Free Plan Features
- ✅ 1 online ngrok process
- ✅ 4 tunnels/ngrok process
- ✅ 40 connections/minute
- ✅ HTTPS tunnels
- ✅ TCP tunnels
- ✅ Random URLs

### Paid Plan Features
- ✅ Custom subdomains
- ✅ Reserved domains
- ✅ More connections
- ✅ IP whitelisting
- ✅ Password protection

---

## 🛠️ Advanced Configuration

### 1. Custom Configuration File

Create `ngrok.yml`:

```yaml
version: "2"
authtoken: YOUR_AUTHTOKEN
tunnels:
  django:
    proto: http
    addr: 8000
    inspect: true
    bind_tls: true
```

Start with:
```bash
ngrok start django
```

### 2. Password Protection (Paid Plan)

```bash
ngrok http 8000 --basic-auth="username:password"
```

### 3. Custom Domain (Paid Plan)

```bash
ngrok http 8000 --hostname=your-custom-domain.ngrok.io
```

### 4. Multiple Tunnels

```bash
# Terminal 1: Django
python manage.py runserver 0.0.0.0:8000

# Terminal 2: Ngrok for Django
ngrok http 8000

# Terminal 3: Another service
ngrok http 3000
```

---

## 📊 Monitoring & Debugging

### Ngrok Web Interface

Access at: `http://127.0.0.1:4040`

**Features:**
- Request inspector
- Response details
- Timing information
- Replay requests
- Traffic statistics

### Django Debug Toolbar

Already configured in your project!

### Logs

**Django Logs:**
```bash
# In Django terminal, you'll see:
[12/Mar/2026 10:30:45] "GET / HTTP/1.1" 200 12345
[12/Mar/2026 10:30:46] "GET /drugs/analysis-system/ HTTP/1.1" 200 23456
```

**Ngrok Logs:**
```bash
# In ngrok terminal, you'll see:
HTTP Requests
-------------
GET /                           200 OK
GET /drugs/analysis-system/     200 OK
```

---

## 🚨 Troubleshooting

### Issue 1: "Invalid Host Header"

**Error:** DisallowedHost at /

**Solution:** Add ngrok domain to ALLOWED_HOSTS

```python
ALLOWED_HOSTS = [
    'localhost',
    '127.0.0.1',
    '.ngrok-free.app',
    '.ngrok.io',
]
```

### Issue 2: CSRF Verification Failed

**Error:** CSRF verification failed

**Solution:** Add to CSRF_TRUSTED_ORIGINS

```python
CSRF_TRUSTED_ORIGINS = [
    'https://*.ngrok-free.app',
    'https://*.ngrok.io',
]
```

### Issue 3: Static Files Not Loading

**Solution:** Collect static files

```bash
python manage.py collectstatic --noinput
```

### Issue 4: Ngrok Not Found

**Solution:** Add ngrok to PATH or use full path

```bash
# Windows
C:\ngrok\ngrok.exe http 8000

# Or add C:\ngrok\ to PATH
```

### Issue 5: Connection Refused

**Solution:** Make sure Django is running on 0.0.0.0:8000

```bash
python manage.py runserver 0.0.0.0:8000
```

---

## 📱 Mobile Testing

### Test on Your Phone

1. Start ngrok tunnel
2. Copy the ngrok URL
3. Open on your phone's browser
4. Test all features!

**Perfect for:**
- Mobile responsiveness testing
- Touch interaction testing
- Real device testing
- Client demos

---

## 🎯 Use Cases

### 1. Client Demo
```
Share ngrok URL with client
They can access your project instantly
No deployment needed!
```

### 2. Mobile Testing
```
Test on real mobile devices
No need for device connection
Works over internet
```

### 3. Team Collaboration
```
Share with team members
Get instant feedback
Collaborative testing
```

### 4. Webhook Testing
```
Test payment gateways
Test API webhooks
Test third-party integrations
```

---

## 📋 Quick Reference Commands

### Start Everything

```bash
# Terminal 1: Django Server
cd "Source Code"
python manage.py runserver 0.0.0.0:8000

# Terminal 2: Ngrok Tunnel
ngrok http 8000
```

### Stop Everything

```bash
# Stop Django: Ctrl+C in Terminal 1
# Stop Ngrok: Ctrl+C in Terminal 2
```

### Check Status

```bash
# Django: Check Terminal 1 output
# Ngrok: Check Terminal 2 output
# Web Interface: http://127.0.0.1:4040
```

---

## 🎉 Success Checklist

- [ ] Ngrok installed
- [ ] Authtoken configured
- [ ] Django settings updated (ALLOWED_HOSTS)
- [ ] CSRF_TRUSTED_ORIGINS added
- [ ] Django running on 0.0.0.0:8000
- [ ] Ngrok tunnel started
- [ ] Public URL working
- [ ] All features accessible
- [ ] Mobile tested
- [ ] Shared with others

---

## 📞 Support

### Ngrok Support
- Documentation: https://ngrok.com/docs
- Community: https://ngrok.com/slack
- Status: https://status.ngrok.com/

### Project Support
- **Phone:** +91-9515222383
- **Email:** avinashchowdary1223ra@gmail.com
- **WhatsApp:** +91-9515222383

---

## 🎓 Tips & Best Practices

### 1. Keep URLs Organized
```
Save your ngrok URL for the session
Share with team members
Update documentation
```

### 2. Monitor Traffic
```
Use ngrok web interface
Check Django logs
Monitor performance
```

### 3. Security
```
Don't share admin credentials
Use strong passwords
Enable authentication if needed
Monitor access logs
```

### 4. Performance
```
Test on different networks
Check loading times
Optimize if needed
```

---

**Ready to share your project with the world!** 🌍

**Next Steps:**
1. Install ngrok
2. Configure authtoken
3. Update Django settings
4. Start servers
5. Share your URL!

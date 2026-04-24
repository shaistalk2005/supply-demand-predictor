# Quick Vercel Deployment Steps

## ✅ You Can Deploy WITHOUT Twilio!

Your app works perfectly without Twilio credentials. When Twilio is not configured:
- OTP is auto-filled in the verification form
- OTP details are printed to console (for testing)
- Everything else works normally

## 1️⃣ Push to GitHub

```bash
# Initialize git and push your code
git init
git add .
git commit -m "Deploy to Vercel"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/retailai.git
git push -u origin main
```

## 2️⃣ Deploy on Vercel

**Option A: Using Vercel Dashboard (Easiest)**
1. Go to https://vercel.com
2. Click "Add New..." → "Project"
3. Connect your GitHub account
4. Select your repository
5. Click "Import"
6. Click "Deploy"

**Option B: Using Vercel CLI**
```bash
npm install -g vercel
cd path/to/project
vercel
```

## 3️⃣ Add Environment Variables (OPTIONAL)

If you have Twilio credentials, go to:
**Project Settings → Environment Variables** and add:

```
TWILIO_ACCOUNT_SID = your_sid_here
TWILIO_AUTH_TOKEN = your_token_here
TWILIO_PHONE_NUMBER = +1234567890
```

**If you don't have Twilio**: Skip this step - app works in development mode!

## 4️⃣ Your Live App

Your app will be available at:
```
https://your-project-name.vercel.app
```

## How It Works Without Twilio

✅ **With Twilio Credentials**: Sends real SMS to phone numbers

✅ **Without Twilio**: 
- OTP is auto-filled on the form
- OTP printed to console (visible in Vercel logs)
- Sign up → Verify with auto-filled OTP → Dashboard

## ⚠️ Important: Database Limitation

**SQLite will NOT persist between deployments** on Vercel. Each deployment creates a fresh database.

### For Testing:
- Run through signup/login flow each time
- or use MongoDB/PostgreSQL (production recommended)

### For Production:
- Use MongoDB Atlas (free tier) or PostgreSQL
- See `VERCEL_DEPLOYMENT_GUIDE.md` for setup

## ✅ Deployment Complete!

Your RetailAI app is now live on Vercel! 🚀

No Twilio? No problem - it's fully functional in development mode!

---

For detailed information, see `VERCEL_DEPLOYMENT_GUIDE.md`

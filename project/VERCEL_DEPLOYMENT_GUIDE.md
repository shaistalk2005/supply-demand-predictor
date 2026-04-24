# RetailAI - Vercel Deployment Guide

## Prerequisites

1. **Vercel Account** - Sign up at https://vercel.com
2. **Git Repository** - Push your code to GitHub/GitLab/Bitbucket
3. **Twilio Account** (optional) - For SMS OTP functionality

## Important Note: Database

**SQLite on Vercel**: Vercel's serverless environment doesn't support persistent local databases. SQLite files created during runtime are lost after each deployment.

### Solution Options:

**Option 1: Use a Cloud Database (Recommended)**
- MongoDB Atlas (Free tier available)
- PostgreSQL (via Railway, Supabase, or Neon)
- Firebase Realtime Database

**Option 2: Quick Fix for Development**
- Use an SQLite file stored in `/tmp` (resets on each deployment)
- For now, we'll use this approach

## Step-by-Step Deployment

### 1. Prepare Your Repository

```bash
# Initialize git if not already done
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Ready for Vercel deployment"

# Push to GitHub (or your preferred git provider)
git push origin main
```

### 2. Create Vercel Project

**Via Vercel Dashboard:**
1. Go to https://vercel.com/dashboard
2. Click "Add New..." → "Project"
3. Import your GitHub repository
4. Select the project folder (if monorepo)
5. Click "Deploy"

**Via Vercel CLI:**
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy from project directory
cd c:\Users\hp\Desktop\final\ project\ of\ 6th\ sem[SSV]\project
vercel
```

### 3. Configure Environment Variables (OPTIONAL)

**Important**: You can deploy WITHOUT Twilio! Your app works perfectly in development mode.

In Vercel Dashboard:
1. Go to your project → **Settings** → **Environment Variables** (optional)
2. Leave blank if you don't have Twilio, OR add if you do:

```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890
```

**Without Twilio**: OTP is auto-filled and printed to console - perfect for testing!

### 4. Verify Deployment

Once deployed, your app will be available at:
```
https://your-project-name.vercel.app
```

## Testing After Deployment

1. Visit your live URL
2. Test sign-up flow
3. Verify OTP functionality
4. Test dashboard features

## Troubleshooting

### Issue: "Module not found" errors
- **Solution:** Ensure all dependencies are in `requirements.txt`
- Run: `pip freeze > requirements.txt`

### Issue: Static files not loading
- **Solution:** Check `vercel.json` routes configuration
- Ensure `static/` folder is properly referenced

### Issue: Database errors
- **Solution:** Database resets on each deployment
- For production, migrate to MongoDB or PostgreSQL

### Issue: Twilio SMS not sending
- **Solution:** Verify Twilio credentials in Vercel environment variables
- Check Twilio account has credits

### Issue: File upload not working
- **Solution:** Vercel has 50MB request limit
- Use cloud storage (AWS S3, Google Cloud Storage) for production

## Optional: Upgrade to Cloud Database

### MongoDB Atlas Setup:

1. **Create MongoDB Account** (Free tier)
   - Visit https://www.mongodb.com/cloud/atlas
   - Create cluster

2. **Update app.py** to use MongoDB instead of SQLite:
   ```python
   from pymongo import MongoClient
   mongo_client = MongoClient(os.environ['MONGODB_URL'])
   db = mongo_client.retailai
   ```

3. **Add to Vercel environment:**
   ```
   MONGODB_URL=mongodb+srv://user:password@cluster0.mongodb.net/retailai
   ```

## Optional: Add Custom Domain

1. Go to Vercel Project Settings → **Domains**
2. Add your custom domain
3. Update DNS records (provided by Vercel)

## Useful Links

- Vercel Python Support: https://vercel.com/docs/concepts/functions/serverless-functions/supported-languages#python
- Flask on Vercel: https://vercel.com/guides/deploying-flask-with-vercel
- MongoDB Atlas: https://www.mongodb.com/cloud/atlas
- Twilio Documentation: https://www.twilio.com/docs

## Support

For deployment issues:
1. Check Vercel logs: Dashboard → Project → Deployments → Logs
2. Review this guide
3. Check framework documentation

---

**Happy Deployment! 🚀**

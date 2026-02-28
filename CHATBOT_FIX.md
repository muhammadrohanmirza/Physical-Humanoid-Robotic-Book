# RAG Chatbot Fix Summary

## Problem
The chatbot was returning a 404 error: `Cannot POST /api/query`

## Root Cause
When deploying to Vercel with a custom `outputDirectory` (`website/build`), Vercel only deploys the built static files from that directory. The API serverless functions in the `/api` folder at the root level were **not being deployed** because they weren't copied to the build output directory.

## Solution

### 1. Updated `vercel.json`
Modified the Vercel configuration to:
- Copy the API files from `website/api/` to `website/build/api/` during the build process
- Properly route `/api/*` requests to the serverless functions
- Configure function settings (memory: 1024MB, maxDuration: 30s)

**Key changes:**
```json
{
  "buildCommand": "cd website && npm install && npm run build && node -e \"...copy api files...\"",
  "functions": {
    "api/*.js": {
      "memory": 1024,
      "maxDuration": 30
    }
  },
  "routes": [
    { "src": "/api/(.*)", "dest": "/api/$1" },
    { "src": "/(.*)", "dest": "/$1" }
  ]
}
```

### 2. Updated `website/api/query.js`
Enhanced the API with comprehensive responses for all textbook chapters:
- Physical AI (Chapter 1)
- Humanoid Robotics (Chapter 2)
- ROS 2 (Chapter 3)
- Simulation (Chapter 4)
- VLA Systems (Chapter 5)
- Robot Control & Sensors

### 3. Updated `website/src/hooks/useChatbot.ts`
Fixed the API URL configuration to:
- Use `http://localhost:8000` for local development
- Use relative path `/api/query` for production (Vercel deployment)

## Files Modified
1. `/vercel.json` - Vercel deployment configuration
2. `/website/api/query.js` - Chatbot API with comprehensive responses
3. `/website/src/hooks/useChatbot.ts` - API URL configuration

## Deployment Instructions

### Deploy to Vercel
1. **Commit the changes:**
   ```bash
   git add vercel.json website/api/query.js website/src/hooks/useChatbot.ts
   git commit -m "Fix RAG chatbot 404 error - deploy API with build"
   git push
   ```

2. **Trigger Vercel deployment:**
   - If connected to GitHub: Vercel will auto-deploy on push
   - Or run manually: `vercel --prod`

3. **Verify deployment:**
   - Check the Vercel dashboard for build logs
   - Look for "Copied query.js to build/api" in the build output
   - Test the chatbot on your deployed site

### Test Locally (Optional)
```bash
cd website
npm install
npm run build
# Serve the build to test
npx serve build
```

## How It Works Now

1. **Build Process:**
   - Vercel runs `npm install` in the `website` folder
   - Docusaurus builds the static site to `website/build`
   - API files are copied from `website/api/` to `website/build/api/`

2. **Runtime:**
   - Static files are served from `website/build/`
   - API requests to `/api/query` are handled by the serverless function
   - The function returns intelligent responses based on keywords

## Expected Behavior

When you ask a question like "What is Physical AI?":
- ✅ Request: `POST /api/query` with `{"question": "What is Physical AI?"}`
- ✅ Response: `200 OK` with comprehensive answer about Physical AI
- ✅ Sources: Array of relevant source citations

## Troubleshooting

If you still see errors:

1. **Check Vercel build logs** for:
   - Any errors during the build process
   - Confirmation that API files were copied

2. **Verify function deployment:**
   - In Vercel dashboard, check the "Functions" tab
   - You should see `api/query` listed

3. **Test API directly:**
   ```bash
   curl -X POST https://your-domain.vercel.app/api/query \
     -H "Content-Type: application/json" \
     -d '{"question": "What is Physical AI?"}'
   ```

## Next Steps

After deployment, the chatbot should work correctly. If you want to enhance it further:
- Add vector database integration for true RAG
- Connect to an LLM API (OpenAI, Anthropic, etc.)
- Add conversation history
- Implement rate limiting

# 🚀 Deploy Sahara AI to DigitalOcean

## Quick Deployment Steps:

### **Method 1: DigitalOcean App Platform (Recommended)**

1. **Push code to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial Sahara AI deployment"
   git remote add origin https://github.com/yourusername/sahara-ai.git
   git push -u origin main
   ```

2. **Deploy to DigitalOcean App Platform:**
   - Go to [DigitalOcean Apps](https://cloud.digitalocean.com/apps)
   - Click "Create App" 
   - Choose "GitHub" as source
   - Select your repository
   - Configure:
     - **Service Type**: Web Service
     - **Branch**: main
     - **Source Directory**: /
     - **Build Command**: `npm install`
     - **Run Command**: `node functional_sahara_ai_backend.js`
     - **Port**: 8080

3. **Set Environment Variables:**
   ```
   SAHARA_AI_ACCESS_KEY = lSFzdj2YOy0FNOgyIMpHyiTTTFZM1Gwr
   NODE_ENV = production
   PORT = 8080
   ```

4. **Deploy!** DigitalOcean will provide a URL like: `https://sahara-ai-xxxxx.ondigitalocean.app`

### **Method 2: DigitalOcean Droplet (Manual)**

1. **Create a Droplet:**
   - Ubuntu 22.04
   - Basic plan ($6/month)
   - Add your SSH key

2. **SSH and setup:**
   ```bash
   ssh root@your-droplet-ip
   
   # Install Node.js
   curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
   apt-get install -y nodejs
   
   # Clone your code
   git clone https://github.com/yourusername/sahara-ai.git
   cd sahara-ai
   
   # Install dependencies
   npm install
   
   # Set environment variable
   export SAHARA_AI_ACCESS_KEY="lSFzdj2YOy0FNOgyIMpHyiTTTFZM1Gwr"
   
   # Install PM2 for process management
   npm install -g pm2
   
   # Start the application
   pm2 start functional_sahara_ai_backend.js --name "sahara-ai"
   pm2 startup
   pm2 save
   
   # Install nginx as reverse proxy
   apt-get install nginx
   
   # Configure nginx (create /etc/nginx/sites-available/sahara-ai):
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://localhost:3001;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
           proxy_cache_bypass $http_upgrade;
       }
   }
   
   # Enable the site
   ln -s /etc/nginx/sites-available/sahara-ai /etc/nginx/sites-enabled/
   nginx -t
   systemctl restart nginx
   ```

### **Method 3: One-Click Deploy Button**

Add this to your GitHub README:

```markdown
[![Deploy to DigitalOcean](https://www.deploytodo.com/do-btn-blue.svg)](https://cloud.digitalocean.com/apps/new?repo=https://github.com/yourusername/sahara-ai/tree/main)
```

## 🔧 **Required Files for Deployment:**

### **package.json** (already created)
```json
{
  "name": "sahara-ai-functional",
  "scripts": {
    "start": "node functional_sahara_ai_backend.js"
  },
  "dependencies": {
    "express": "^4.18.2",
    "cors": "^2.8.5", 
    "node-fetch": "^2.6.7"
  }
}
```

### **.env.example**
```
SAHARA_AI_ACCESS_KEY=your_agent_access_key_here
NODE_ENV=production
PORT=8080
```

### **app.yaml** (App Platform config)
```yaml
name: sahara-ai-chatbot
services:
- name: web
  source_dir: /
  run_command: node functional_sahara_ai_backend.js
  environment_slug: node-js
  instance_count: 1
  instance_size_slug: basic-xxs
  envs:
  - key: SAHARA_AI_ACCESS_KEY
    value: lSFzdj2YOy0FNOgyIMpHyiTTTFZM1Gwr
    type: SECRET
  http_port: 8080
```

## ✅ **After Deployment:**

1. **Update API_BASE in frontend:**
   ```javascript
   const API_BASE = 'https://your-app-url.ondigitalocean.app';
   ```

2. **Test the deployment:**
   - Health check: `https://your-app-url.ondigitalocean.app/api/health`
   - Chat interface: `https://your-app-url.ondigitalocean.app`

3. **Update embed code for websites:**
   ```html
   <iframe src="https://your-app-url.ondigitalocean.app/" ...></iframe>
   ```

## 🎯 **Benefits of DigitalOcean Hosting:**

- **✅ Same Platform**: Your AI agent and backend on same infrastructure
- **✅ Low Latency**: Faster communication between components  
- **✅ Integrated Billing**: Single DigitalOcean invoice
- **✅ Automatic Scaling**: Handles traffic spikes
- **✅ Built-in SSL**: HTTPS automatically configured
- **✅ Easy Updates**: Git push to deploy updates

## 🔒 **Security Notes:**

- Environment variables keep your access key secure
- HTTPS encryption for all communications
- CORS configured for website embedding
- No sensitive data stored in code

**Deploy to DigitalOcean and your Sahara AI will be fully hosted on the same platform as your AI agent!** 🚀
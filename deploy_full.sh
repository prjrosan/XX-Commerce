#!/bin/bash

# Full deployment script for XX-Commerce to school server
# This script uploads all necessary files and sets up the server
# Usage: ./deploy_full.sh

echo "🚀 Deploying XX-Commerce to school server..."
echo ""

# School server details
SCHOOL_SERVER="student_user18@172.16.6.100"
SCHOOL_PATH="/home/student_user18/XX-Commerce"

# Check if SSH connection works
echo "🔌 Testing SSH connection..."
ssh -o ConnectTimeout=5 "$SCHOOL_SERVER" "echo 'Connection successful'" || {
    echo "❌ Cannot connect to school server. Please check:"
    echo "   1. SSH access is configured"
    echo "   2. Server address is correct: $SCHOOL_SERVER"
    echo "   3. You have network access to the server"
    exit 1
}

echo "✅ SSH connection successful"
echo ""

# Create directory structure on server
echo "📁 Creating directory structure on server..."
ssh "$SCHOOL_SERVER" "mkdir -p $SCHOOL_PATH/{store,xxcommerce,templates,static,media/products,store/migrations,store/management/commands}"

# Files and directories to deploy
echo "📦 Uploading files..."
echo ""

# Core Django files
echo "  → Core files..."
scp manage.py requirements.txt "$SCHOOL_SERVER:$SCHOOL_PATH/" 2>/dev/null && echo "    ✅ Core files" || echo "    ❌ Failed"

# Store app
echo "  → Store app..."
scp store/*.py "$SCHOOL_SERVER:$SCHOOL_PATH/store/" 2>/dev/null && echo "    ✅ Store app" || echo "    ❌ Failed"
scp -r store/migrations/ "$SCHOOL_SERVER:$SCHOOL_PATH/store/" 2>/dev/null && echo "    ✅ Migrations" || echo "    ❌ Failed"
scp -r store/management/ "$SCHOOL_SERVER:$SCHOOL_PATH/store/" 2>/dev/null && echo "    ✅ Management commands" || echo "    ❌ Failed"

# XX-Commerce project
echo "  → Project settings..."
scp xxcommerce/*.py "$SCHOOL_SERVER:$SCHOOL_PATH/xxcommerce/" 2>/dev/null && echo "    ✅ Project settings" || echo "    ❌ Failed"

# Templates
echo "  → Templates..."
scp -r templates/ "$SCHOOL_SERVER:$SCHOOL_PATH/" 2>/dev/null && echo "    ✅ Templates" || echo "    ❌ Failed"

# Static files
echo "  → Static files..."
scp -r static/ "$SCHOOL_SERVER:$SCHOOL_PATH/" 2>/dev/null && echo "    ✅ Static files" || echo "    ❌ Failed"

echo ""
echo "🔧 Running setup commands on school server..."
echo ""

# Run setup commands on school server
ssh "$SCHOOL_SERVER" << 'ENDSSH'
cd /home/student_user18/XX-Commerce

echo "  → Installing dependencies..."
pip3 install -r requirements.txt --quiet 2>&1 | grep -v "already satisfied" || echo "    ⚠️  Some packages may need manual installation"

echo "  → Running migrations..."
python3 manage.py migrate --noinput 2>&1 | tail -5 || echo "    ⚠️  Migration may have issues"

echo "  → Collecting static files..."
python3 manage.py collectstatic --noinput 2>&1 | tail -3 || echo "    ⚠️  Static files collection may have issues"

echo "  → Setting permissions..."
chmod 755 media media/products 2>/dev/null || echo "    ⚠️  Permission setting skipped"

echo ""
echo "✅ Server setup completed!"
echo ""
echo "📝 Next steps:"
echo "   1. Create .env file on server with your configuration"
echo "   2. Test email configuration: python3 debug_email.py"
echo "   3. Start server: python3 manage.py runserver 0.0.0.0:50018"
ENDSSH

echo ""
echo "🎉 Deployment completed!"
echo ""
echo "⚠️  IMPORTANT: Don't forget to:"
echo "   1. Create .env file on server with Gmail credentials"
echo "   2. Set DEBUG=False for production"
echo "   3. Configure ALLOWED_HOSTS properly"
echo ""
echo "See DEPLOYMENT_GUIDE.md for detailed instructions."


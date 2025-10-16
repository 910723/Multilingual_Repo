#!/bin/bash
# setup.sh - Automated setup script for Flask Translation System

set -e

echo "=========================================="
echo "SA Language Translation System - Setup"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Step 1: Check Python version
echo -e "${YELLOW}[1/8] Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed. Please install Python 3.8+${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo -e "${GREEN}✓ Python ${PYTHON_VERSION} found${NC}"
echo ""

# Step 2: Create virtual environment
echo -e "${YELLOW}[2/8] Creating virtual environment...${NC}"
if [ -d "venv" ]; then
    echo "Virtual environment already exists"
else
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi
echo ""

# Step 3: Activate virtual environment
echo -e "${YELLOW}[3/8] Activating virtual environment...${NC}"
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

# Step 4: Upgrade pip
echo -e "${YELLOW}[4/8] Upgrading pip...${NC}"
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo -e "${GREEN}✓ pip upgraded${NC}"
echo ""

# Step 5: Install requirements
echo -e "${YELLOW}[5/8] Installing dependencies...${NC}"
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo -e "${GREEN}✓ Dependencies installed${NC}"
else
    echo -e "${RED}requirements.txt not found${NC}"
    exit 1
fi
echo ""

# Step 6: Create directory structure
echo -e "${YELLOW}[6/8] Creating directory structure...${NC}"
mkdir -p app/{templates,static/{css,js,uploads,downloads},models/cache,utils,config}
mkdir -p logs tests docs
echo -e "${GREEN}✓ Directory structure created${NC}"
echo ""

# Step 7: Create environment file
echo -e "${YELLOW}[7/8] Creating environment configuration...${NC}"
if [ ! -f ".env" ]; then
    cat > .env << 'EOF'
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=change-this-secret-key-in-production
LOG_LEVEL=INFO
EOF
    echo -e "${GREEN}✓ .env file created${NC}"
else
    echo ".env already exists"
fi
echo ""

# Step 8: Set permissions
echo -e "${YELLOW}[8/8] Setting up permissions...${NC}"
chmod +x run.py 2>/dev/null || true
chmod 755 app/static/uploads
chmod 755 app/static/downloads
echo -e "${GREEN}✓ Permissions set${NC}"
echo ""

# Success message
echo -e "${GREEN}=========================================="
echo "Setup Complete! ✓"
echo "==========================================${NC}"
echo ""
echo -e "${YELLOW}To start the application:${NC}"
echo "  1. Activate environment: source venv/bin/activate"
echo "  2. Run: python run.py"
echo "  3. Open browser: http://localhost:5000"
echo ""
echo -e "${YELLOW}For production deployment:${NC}"
echo "  export FLASK_ENV=production"
echo "  gunicorn --workers 4 --bind 0.0.0.0:5000 'app:create_app()'"
echo ""
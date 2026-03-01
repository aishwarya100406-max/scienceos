#!/usr/bin/env python3
"""
ScienceOS Setup Script
Automates the initial setup process
"""
import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def run_command(cmd, cwd=None):
    """Run a shell command"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True
        )
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def check_prerequisites():
    """Check if required tools are installed"""
    print_header("Checking Prerequisites")
    
    # Check Python
    python_version = sys.version_info
    if python_version < (3, 11):
        print(f"❌ Python 3.11+ required, found {python_version.major}.{python_version.minor}")
        return False
    print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check Node.js
    success, output = run_command("node --version")
    if not success:
        print("❌ Node.js not found. Please install Node.js 18+")
        return False
    node_version = output.strip()
    print(f"✅ Node.js {node_version}")
    
    # Check npm
    success, output = run_command("npm --version")
    if not success:
        print("❌ npm not found")
        return False
    npm_version = output.strip()
    print(f"✅ npm {npm_version}")
    
    return True

def setup_backend():
    """Setup backend environment"""
    print_header("Setting Up Backend")
    
    backend_dir = Path("backend")
    
    # Create virtual environment
    print("Creating virtual environment...")
    venv_path = backend_dir / "venv"
    if not venv_path.exists():
        success, _ = run_command(f"{sys.executable} -m venv venv", cwd=backend_dir)
        if success:
            print("✅ Virtual environment created")
        else:
            print("❌ Failed to create virtual environment")
            return False
    else:
        print("✅ Virtual environment already exists")
    
    # Determine pip path
    if sys.platform == "win32":
        pip_path = venv_path / "Scripts" / "pip"
    else:
        pip_path = venv_path / "bin" / "pip"
    
    # Install dependencies
    print("Installing Python dependencies (this may take a few minutes)...")
    success, output = run_command(
        f"{pip_path} install -r requirements.txt",
        cwd=backend_dir
    )
    if success:
        print("✅ Python dependencies installed")
    else:
        print("❌ Failed to install dependencies")
        print(output)
        return False
    
    # Create .env file if it doesn't exist
    env_file = backend_dir / ".env"
    env_example = backend_dir / ".env.example"
    
    if not env_file.exists() and env_example.exists():
        print("Creating .env file...")
        with open(env_example, 'r') as f:
            content = f.read()
        with open(env_file, 'w') as f:
            f.write(content)
        print("✅ .env file created")
        print("⚠️  Please edit backend/.env and add your OPENAI_API_KEY")
    else:
        print("✅ .env file already exists")
    
    # Create data directories
    data_dir = backend_dir / "data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "chroma").mkdir(exist_ok=True)
    (backend_dir / "logs").mkdir(exist_ok=True)
    print("✅ Data directories created")
    
    return True

def setup_frontend():
    """Setup frontend environment"""
    print_header("Setting Up Frontend")
    
    frontend_dir = Path("frontend")
    
    # Install dependencies
    print("Installing Node.js dependencies (this may take a few minutes)...")
    success, output = run_command("npm install", cwd=frontend_dir)
    if success:
        print("✅ Node.js dependencies installed")
    else:
        print("❌ Failed to install dependencies")
        print(output)
        return False
    
    return True

def print_next_steps():
    """Print instructions for next steps"""
    print_header("Setup Complete! 🎉")
    
    print("Next steps:")
    print("\n1. Add your OpenAI API key to backend/.env:")
    print("   OPENAI_API_KEY=your_key_here")
    
    print("\n2. Start the backend (Terminal 1):")
    if sys.platform == "win32":
        print("   cd backend")
        print("   venv\\Scripts\\activate")
        print("   python main.py")
    else:
        print("   cd backend")
        print("   source venv/bin/activate")
        print("   python main.py")
    
    print("\n3. Start the frontend (Terminal 2):")
    print("   cd frontend")
    print("   npm run dev")
    
    print("\n4. Open your browser:")
    print("   http://localhost:5173")
    
    print("\n5. Ingest some papers to get started:")
    print('   curl -X POST "http://localhost:8000/api/literature/ingest/arxiv" \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"query": "machine learning", "max_results": 10}\'')
    
    print("\nFor more details, see QUICKSTART.md")
    print("\n" + "="*60 + "\n")

def main():
    """Main setup function"""
    print_header("ScienceOS Setup")
    print("This script will set up your development environment")
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n❌ Prerequisites check failed. Please install required tools.")
        sys.exit(1)
    
    # Setup backend
    if not setup_backend():
        print("\n❌ Backend setup failed")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("\n❌ Frontend setup failed")
        sys.exit(1)
    
    # Print next steps
    print_next_steps()

if __name__ == "__main__":
    main()

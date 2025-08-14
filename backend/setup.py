
import os
import sys
import subprocess
import json
from pathlib import Path


def print_header():
    """Print setup header"""
    print("\n" + "=" * 60)
    print("🚀 SMART LIBRARIAN AI - SETUP SCRIPT")
    print("=" * 60)
    print("Acest script va configura automat environment-ul pentru proiect")


def check_python_version():
    """Check if Python version is compatible"""
    print("\n🐍 Verific versiunea Python...")

    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ este necesar!")
        print(f"   Versiunea ta: {sys.version}")
        return False

    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} - OK")
    return True


def create_venv():
    """Create virtual environment"""
    print("\n📦 Creez virtual environment...")

    venv_path = Path("../venv")

    if venv_path.exists():
        print("⚠️  Virtual environment există deja")
        response = input("Dorești să îl recreez? (y/n): ").lower()
        if response == 'y':
            print("🗑️  Șterg environment-ul existent...")
            import shutil
            shutil.rmtree(venv_path)
        else:
            print("⏭️  Folosesc environment-ul existent")
            return True

    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment creat cu succes!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Eroare la crearea venv: {e}")
        return False


def install_dependencies():
    """Install required packages"""
    print("\n📥 Instalez dependențele...")

    # Determine pip path
    if os.name == 'nt':  # Windows
        pip_path = Path("../venv/Scripts/pip.exe")
    else:  # Linux/Mac
        pip_path = Path("venv/bin/pip")

    if not pip_path.exists():
        print("❌ Nu găsesc pip în virtual environment!")
        return False

    try:
        # Upgrade pip first
        subprocess.run([str(pip_path), "install", "--upgrade", "pip"], check=True)

        # Install requirements
        subprocess.run([str(pip_path), "install", "-r", "requirements.txt"], check=True)

        print("✅ Dependențele au fost instalate cu succes!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Eroare la instalarea dependențelor: {e}")
        return False


def setup_env_file():
    """Setup environment file"""
    print("\n🔑 Configurez fișierul .env...")

    env_file = Path(".env")

    if env_file.exists():
        print("⚠️  Fișierul .env există deja")
        with open(env_file, 'r') as f:
            content = f.read()
            if "OPENAI_API_KEY" in content:
                print("✅ API key pare să fie deja configurat")
                return True

    api_key = input("\n🔐 Introdu OpenAI API Key-ul tău: ").strip()

    if not api_key:
        print("⚠️  Niciun API key introdus. Îl vei putea seta mai târziu.")
        api_key = "your_openai_api_key_here"

    try:
        with open(".env", "w") as f:
            f.write(f"OPENAI_API_KEY={api_key}\n")

        print("✅ Fișierul .env a fost creat!")

        if api_key == "your_openai_api_key_here":
            print("⚠️  Nu uita să setezi API key-ul real în fișierul .env!")

        return True
    except Exception as e:
        print(f"❌ Eroare la crearea fișierului .env: {e}")
        return False


def create_run_scripts():
    """Create convenient run scripts"""
    print("\n📝 Creez scripturi de rulare...")

    # Windows batch script
    windows_script = """@echo off
echo 🚀 Starting Smart Librarian AI (Streamlit)...
call venv\\Scripts\\activate
streamlit run main.py
pause
"""

    # Linux/Mac shell script
    unix_script = """#!/bin/bash
echo "🚀 Starting Smart Librarian AI (Streamlit)..."
source venv/bin/activate
streamlit run main.py
"""

    # CLI version scripts
    windows_cli_script = """@echo off
echo 🚀 Starting Smart Librarian AI (CLI)...
call venv\\Scripts\\activate
python cli_librarian.py
pause
"""

    unix_cli_script = """#!/bin/bash
echo "🚀 Starting Smart Librarian AI (CLI)..."
source venv/bin/activate
python cli_librarian.py
"""

    try:
        # Create Windows scripts
        with open("run_streamlit.bat", "w") as f:
            f.write(windows_script)
        with open("run_cli.bat", "w") as f:
            f.write(windows_cli_script)

        # Create Unix scripts
        with open("run_streamlit.sh", "w") as f:
            f.write(unix_script)
        with open("run_cli.sh", "w") as f:
            f.write(unix_cli_script)

        # Make Unix scripts executable
        if os.name != 'nt':
            os.chmod("run_streamlit.sh", 0o755)
            os.chmod("run_cli.sh", 0o755)

        print("✅ Scripturi de rulare create!")
        return True
    except Exception as e:
        print(f"❌ Eroare la crearea scripturilor: {e}")
        return False


def verify_setup():
    """Verify that everything is set up correctly"""
    print("\n🔍 Verific instalarea...")

    # Check files
    required_files = ["main.py", "cli_librarian.py", "requirements.txt", ".env"]
    missing_files = []

    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)

    if missing_files:
        print(f"❌ Fișiere lipsă: {', '.join(missing_files)}")
        return False

    # Check venv
    if not Path("../venv").exists():
        print("❌ Virtual environment nu există!")
        return False

    print("✅ Toate fișierele sunt prezente!")
    return True


def print_next_steps():
    """Print instructions for next steps"""
    print("\n" + "=" * 60)
    print("🎉 SETUP COMPLETAT CU SUCCES!")
    print("=" * 60)
    print("\n📋 PAȘII URMĂTORI:")
    print("\n1️⃣  Activează virtual environment:")

    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
        print("\n2️⃣  Rulează aplicația:")
        print("   • Streamlit UI: run_streamlit.bat (dublu-click)")
        print("   • CLI Version: run_cli.bat (dublu-click)")
        print("   • Manual: streamlit run main.py")
    else:  # Linux/Mac
        print("   source venv/bin/activate")
        print("\n2️⃣  Rulează aplicația:")
        print("   • Streamlit UI: ./run_streamlit.sh")
        print("   • CLI Version: ./run_cli.sh")
        print("   • Manual: streamlit run main.py")

    print("\n3️⃣  Testează funcționalitatea:")
    print("   python test_librarian.py")
    print("   python test_librarian.py --interactive")

    print("\n📚 EXEMPLE DE ÎNTREBĂRI:")
    print("   • 'Vreau o carte despre libertate și control social'")
    print("   • 'Ce-mi recomanzi dacă iubesc poveștile fantastice?'")
    print("   • 'Caut o carte despre dragoste și prejudecăți'")

    print("\n🌐 ACCES WEB:")
    print("   Streamlit va fi disponibil la: http://localhost:8501")

    print("\n📖 DOCUMENTAȚIE:")
    print("   Vezi README.md pentru detalii complete")

    print("\n" + "=" * 60)


def main():
    """Main setup function"""

    print_header()

    # Run setup steps
    steps = [
        ("Versiunea Python", check_python_version),
        ("Virtual Environment", create_venv),
        ("Dependențe", install_dependencies),
        ("Configurare .env", setup_env_file),
        ("Scripturi de rulare", create_run_scripts),
        ("Verificare finală", verify_setup)
    ]

    for step_name, step_func in steps:
        print(f"\n⏳ {step_name}...")

        if not step_func():
            print(f"❌ Setup-ul a eșuat la pasul: {step_name}")
            print("🔧 Verifică erorile de mai sus și încearcă din nou")
            sys.exit(1)

    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Setup întrerupt de utilizator!")
    except Exception as e:
        print(f"\n❌ Eroare neașteptată: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
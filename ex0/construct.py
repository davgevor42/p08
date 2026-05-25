import sys
import os

if __name__ == "__main__":
    if (sys.prefix != sys.base_prefix):
        print("\nMATRIX STATUS: Welcome to the construct\n")
        print(f"Current Python: {sys.executable}")
        env_path = os.environ.get('VIRTUAL_ENV', 'None detected')
        print(f"Virtual Environment: {os.path.basename(env_path)}")
        print(f"Environment Path: {env_path}\n")
        print("SUCCESS: You're in an isolated environment!\n"
              "Safe to install packages without affecting\n"
              "the global system.\n")
        print("Package installation path:")
        py_version = f"python{sys.version_info.major}.{sys.version_info.minor}"
        site_packages_path = os.path.join(env_path, 'lib', py_version, 'site-packages')
        print(site_packages_path)
    else:
        print("\nMATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        env_path = os.environ.get('VIRTUAL_ENV', 'None detected')
        print(f"Virtual Environment: {os.path.basename(env_path)}\n")
        print("WARNING: You're in the global environment!\n"
              "The machines can see everything you install.\n")
        print("To enter the construct, run:\n"
              "python -m venv matrix_env\n"
              "source matrix_env/bin/activate # On Unix\n"
              "matrix_env/Scripts/activate # On Windows\n")
        print("Then run this program again.")


"""Validate all locale data."""

import subprocess
import sys
from pathlib import Path

def validate_all():
    """Run validation on all locale data."""
    base_dir = Path(__file__).parent.parent
    validate_script = base_dir / "tests" / "validate_data.py"
    
    if not validate_script.exists():
        print("❌ Validation script not found!")
        print(f"Expected: {validate_script}")
        sys.exit(1)
    
    print("🔍 Running validation on all locale data...")
    print()
    
    try:
        result = subprocess.run([sys.executable, str(validate_script)], 
                              capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        sys.exit(result.returncode)
    
    except Exception as e:
        print(f"❌ Error running validation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    validate_all()

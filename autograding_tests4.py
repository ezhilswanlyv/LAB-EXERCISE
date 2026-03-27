import subprocess
import sys

def test_program():
    try:
        output = subprocess.check_output([sys.executable, "program.py"]).decode()

        assert "Jai" in output
        assert "Princi" in output
        assert "Gaurav" in output
        assert "Anuj" in output
        assert "Qualification" in output

        print("All tests passed")
        
    except:
        print("Test failed")
        exit(1)

test_program()

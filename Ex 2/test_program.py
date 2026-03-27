import subprocess

result = subprocess.run(
    ["python", "ex2/Ex2_sum.py"],
    capture_output=True,
    text=True
)

output = result.stdout.strip()

if "expected_output" in output:
    print("PASS")
else:
    print("FAIL")
    exit(1)

import os
import subprocess
from robot.variables import Variables

# --- Step 1: Load config.resource variables ---
vars = Variables()
vars.load_resource('config.resource')

# --- Step 2: Helper to get value: CI/CD env overrides Robot defaults ---
def get_var(name):
    return os.environ.get(name, vars.get('${' + name + '}', None))

# --- Step 3: Decide Robot vs Pabot ---
parallel = get_var("PARALLEL")
if parallel == "1":
    cmd = [
        "pabot",
        "--processes", "4",
        "--testlevelsplit",
        "-d", "output",
        "--loglevel", "TRACE"
    ]
else:
    cmd = [
        "robot",
        "-d", "output",
        "--loglevel", "TRACE"
    ]

# --- Step 4: Add all variables ---
variables = ["HEADLESS", "URL", "USERNAME", "PASSWORD", "BROWSER", "DB", "SERVER", "USERPASSWORD"]
for var in variables:
    value = get_var(var)
    if value is not None:
        cmd += ["-v", f"{var}:{value}"]

# --- Step 5: Get test suites list ---
test_suites_env = os.environ.get("TEST_SUITES")
if test_suites_env:
    test_suites = test_suites_env.split(",")
else:
    # Read from config.resource
    test_suites = vars.get('@{TEST_SUITES}', [])

cmd += test_suites

# --- Step 6: Run the command ---
print("Running command:")
print(" ".join(cmd))
subprocess.run(cmd)

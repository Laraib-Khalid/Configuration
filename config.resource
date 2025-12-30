*** Variables ***
# --- Headless ---
${HEADLESS}       True

# --- URL ---
${URL}            http://localhost:8080

# --- Credentials ---
${USERNAME}       local_admin
${PASSWORD}       local_pass

# --- Browser selection ---
${BROWSER}        chrome

# --- Parallel execution ---
${PARALLEL}       0                 # 0=Robot, 1=Pabot

# --- Optional extra variables ---
${DB}             local_db
${SERVER}         localhost
${USERPASSWORD}   user123

# --- Test suites list ---
@{TEST_SUITES}
...    tests/test_suite1.robot
...    tests/test_suite2.robot
...    tests/test_suite3.robot

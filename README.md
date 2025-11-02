Lito's Modem Project (LMP)
--------------------------


## Structure

```
/
├── docker-compose.yml
├── Jenkinsfile               # (for Jenkins example)
├── .github/
│   └── workflows/
│       └── snmp-test.yml     # (for GitHub Actions example)
└── src
    ├── snmpsim/              # Fake DUT while we set this up. Should be removed when done in favor of real DUT
    │   ├── Dockerfile
    │   └── data/
    │       └── sample.snmprec
    └── test_suites/          # The actual tests.
    │   ├── Dockerfile
    │   ├── requirements.txt
    │   └── test_snmp_basic.py
    └── device_profiles/      # Will contain "drivers" for all auxeleray hardware used to test DUTs

```


## How It Works

1. `docker-compose up` starts snmp-sim (SNMP device) and then runs `snmp-tests`.
2. The test container runs `pytest`, which uses `pysnmp` to query OIDs.
3. CI (either Jenkins or GitHub Actions) reports pass/fail status.
4. You can extend with:
   1. `pytest-html` for HTML reports 
   2. `pytest-xdist` for parallel tests 
   3. Parameterized test suites for multiple SNMP devices

## Jenkins Notes
You’ll have Jenkins installed on your CI host and connected to Git.
- The pipeline spins up both containers, runs tests, and tears down.
- You can add JUnit XML reporting by running pytest --junitxml=report.xml and using Jenkins’ JUnit plugin.
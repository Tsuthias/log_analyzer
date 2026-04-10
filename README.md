\# Log Analyzer - Brute Force Detection Tool



\## Overview

This project simulates a Security Operations Center (SOC) log analysis workflow. It processes authentication logs to detect suspicious login behavior such as brute force attempts and potential account compromise.



\## Features

\- Parses authentication log files

\- Detects repeated failed login attempts

\- Identifies potential brute force attacks

\- Flags external IP activity

\- Detects successful logins after multiple failures (possible compromise)

\- Tracks targeted user accounts



\## Technologies Used

\- Python 3



\## How It Works

The script:

1\. Reads log entries from a file

2\. Extracts IP addresses and usernames

3\. Tracks failed and successful login attempts

4\. Applies detection rules to identify suspicious patterns

5\. Outputs a structured security report



\## Example Output


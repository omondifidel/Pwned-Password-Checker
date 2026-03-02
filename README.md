 Pwned-Password-Checker
A privacy-first Python tool that uses k-Anonymity to check if a password has been compromised in a data breach without ever exposing the actual password to the internet.

 Overview
This project communicates with the Have I Been Pwned API to search through billions of leaked passwords. By using cryptographic hashing and the k-Anonymity model, the tool ensures that neither the API provider nor any middleman can ever see the user's plain-text password.

 Features
Privacy-Focused: Only the first 5 characters of a SHA-1 hash (the "Prefix") are sent over the network.

Efficient Matching: Performs local suffix-matching against an API-returned range of results.

CLI-Ready: Designed to take input directly from the terminal for quick security audits.

 The Blueprint (How it Works)
The tool follows a specific architectural flow to maintain 100% user privacy:

Local Hashing: The password is converted into a SHA-1 hash locally using Python's hashlib.

Prefix Split: The hash is split into a 5-character prefix and a 35-character suffix.

Anonymized Request: The 5-character prefix is sent to the HIBP API.

Range Response: The API returns a list of all leaked password suffixes that start with that same prefix.

Local Match: The script loops through the list locally to see if your suffix exists in the breach database.

 Tech Stack
Language: Python 3.x

Libraries: hashlib (Security), requests (API communication), sys (CLI arguments)

API: Have I Been Pwned (Passwords API)

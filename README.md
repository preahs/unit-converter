# Unit Converter

This program converts between units (bytes→GiB, seconds→human-readable uptime, CIDR→host count)

This unit converter is 1/3 learning projects for Python. This series is meant as a learning experience and so I can brush up on scripting in Python, and keep my programming skills sharp in general. Below is the roadmap.

**Phase 1 — Core Language (small, fast projects)**

Goal: get fluent with data types, control flow, functions, error handling, comprehensions, and modules.

**Project 1 — Unit / config converter CLI.** <-- You are here
Build a command-line tool that converts between units (bytes→GiB, seconds→human-readable uptime, CIDR→host count). Learns: functions, arithmetic, string formatting, f-strings, basic argparse. Stretch: read conversions from a config file.

**Project 2 — Password / passphrase generator.**
Generate secure passwords and Diceware-style passphrases. Learns: the secrets module (not random — know why), string manipulation, the string constants. Tie-in: a real tool you'll actually use; ship it with proper CLI flags. Stretch: add an entropy estimate and a "check against a wordlist" mode.

**Project 3 — Homelab service checker.**
Read a list of host:port pairs and report which of your services are up. Learns: lists, dicts, loops, exceptions (try/except), the socket module. Tie-in: point it at your actual Traefik-fronted services. Stretch: color output, exit codes for scripting, a --json flag.

Concepts to nail here: comprehensions ([x for x in ...]), dict/set comprehensions, slicing, enumerate/zip, f-strings, exception handling, and the difference between mutable and immutable types.

**Resources:**

Automate the Boring Stuff with Python by Al Sweigart — free online. Work through chapters 1–6 here.
Exercism Python track — small problems with mentor feedback, great for absorbing idioms.

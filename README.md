# terib

TLS certificate validity checker: feed terib the certificate files you care about and it returns what it noticed about start dates and related fields, then stops.

terib, written in Python, looks at when certificates begin to be valid.

## Other documents

- How to use it: see USAGE.md
- How it is put together: see DESIGN.md

## Why it exists

People often treat this as a closed problem. The details say otherwise: a PEM file may list its certificates in whatever sequence, although a server should present the end entity one before the rest, and whenever subject alternative names exist, current software pays no attention to the common name.

## Installation

```sh
cd terib && pip3 install --user .
```

A lone script does the work using nothing beyond what Python bundles. Version 3.10 of the interpreter is the minimum.

## Invocation

```sh
python3 -m terib chain.pem
```

From inside another script:

```python
import sys
import main

sys.exit(main.run(['chain.pem', '--format', 'ndjson']))
```

You get 0 if all is well, 1 if something was flagged, and 4 when the input defeats the reader.

## Command switches

| Option | Behaviour |
|---|---|
| `--limit N` | stop after examining N certs |
| `--fail-fast` | abort on the very first problem |
| `--silent` | keep quiet and communicate by status alone |
| `--write` | emit a corrected version named <input>.fixed |
| `-` | accept data piped through standard input |

## Problems it reports

- Certificates issued by public authorities have a maximum validity period, and that maximum is shrinking over time.
- A star in a name matches a single level of subdomain and nothing deeper.
- Your server has to hand over the intermediates itself, since software connecting to it seldom goes looking for them.

## Common queries

**Is there a limit on input size?**
Each cert is handled in turn, so only storage space restricts you, never RAM.

**What is the reason for a single script?**
Teams can drop it into their tree and audit every line quickly.


## Current shortcomings

Getting identical, right answers mattered more than going fast.

## Contributing

Send a minimal certificate that triggers the fault and it moves to the front of the line.

## Background on certificates

The order inside a PEM file is free, yet a web server should send its own certificate ahead of the chain. Where a SAN extension exists, today's software disregards the CN in the subject. Authorities may only issue public certificates for a bounded span, and the bound keeps tightening. A wildcard entry stands in for one dot separated part, never two. Servers must supply intermediate authorities during the handshake because few connecting programs will download them. If a machine's clock runs behind, a newly issued certificate appears to be from the future.

## What the report looks like

```
terib | cert no. 1 | heads up | the order inside a PEM file is free, yet a web server should send its own certificate ahead of the chain
terib | cert no. 2 | heads up | where a SAN extension exists, today's software disregards the CN in the subject
terib | cert no. 3 | good | authorities may only issue public certificates for a bounded span, and the bound keeps tightening
terib | cert no. 4 | heads up | A wildcard entry stands in for one dot separated part, never two
```

## Verification

Sample inputs sit next to their intended reports, one per rule, and any difference between actual and intended output counts as failure. Fixing a defect adds a matching sample.

## Design decisions

Order of results never varies between runs. Problems are written to standard output while the program's own complaints use standard error. It starts out demanding, and you loosen it through switches.

## Release notes

- The main branch is still being developed.

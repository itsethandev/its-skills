# Example: one rule, three entry points

Parcel imports shipping rates. A contributor changing the importer needs a regression fixture. The README points to the contributor guide by purpose. Agent instructions route both implementation and review to the same rule.

## README.md

````markdown
# Parcel

Shipping clerks use Parcel to compare carrier quotes for a shipment.

## Setup

Run `npm ci` from the project root.

## Usage

```sh
npm start -- quotes/sample.csv
```

Parcel prints the lowest quote first. The sample starts with `Rail: $12.00`.

## Documentation

- [Contributing](CONTRIBUTING.md) — change an importer and check the result.
- [Agent guidance](AGENTS.md) — find required reading for coding tasks.
````

## CONTRIBUTING.md

```markdown
# Contributing

Start with [project setup](README.md#setup).

## Change an importer

For each new carrier format, add a sample quote and its expected price to
`fixtures/`. Include the carrier's rounding rule in the expected price.

## Verification

Run `npm test` before submitting changes. It compares the imported prices
with the expected prices for every carrier.
```

## AGENTS.md

```markdown
# AGENTS

- Before changing or reviewing code, read [Contributing](CONTRIBUTING.md).
```

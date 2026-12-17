#!/usr/bin/env python3
"""Write the Node.js 22 JSON cleanup program to /output/entry.txt."""
import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index the first record seen for each id.
// Later duplicates are dropped, whatever data they carry.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Ids are unique now, so comparing directly (never subtracting)
// stays exact for negative and large safe-integer ids alike.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : 1,
);

// Records pass through untouched, so every field is preserved.
process.stdout.write(JSON.stringify(sorted));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

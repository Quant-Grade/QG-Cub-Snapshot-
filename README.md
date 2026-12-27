# Cub Snapshot

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Context engineering

Cub Snapshot turns selected project material into a bounded briefing. I wanted an incoming agent to see what the previous session actually read and where its evidence stopped.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Cub-Snapshot-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Cub-Snapshot-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-snapshot.md)

## A useful handoff admits what it skipped

A filename in an inventory can mean the document was examined, was only referenced or could not be read. A valid output receipt cannot resolve those differences after the fact.

![Inventory → Review → Budget → Receipt. File listed. Outside budget. Record the omission.](docs/decision.svg)

**Briefing tools · byte-budget exercise.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

Cub Snapshot turns selected project folders into a compact Markdown briefing. A reader gets the entry points, reviewed descriptions and a record of what the scan covered. The scarce resource is attention. An old explanation that sounds certain can cost more than an honest blank.

## From reviewed note to current briefing

A reviewed claim points to a specific source file and its content fingerprint. A later scan compares the file with the version the reviewer used. A match allows the note to travel with the briefing. A changed file remains discoverable, but the earlier claim needs another review. An unreadable file gets a different explanation because the scan never observed its contents.

The documented scanner limits directory depth and entry count. Its default Markdown budget is 28,000 UTF-8 bytes. The renderer can shorten lists and condense launcher information. When even the compact form cannot preserve the scope and essential notes, the caller has to reduce the selection or increase the budget.

<details>
<summary>Inspect the responsibilities</summary>

- **Scope** · Select roots explicitly and retain the counters for skipped or unreadable material.
- **Briefing** · Choose reviewed claims whose evidence is current. Shorten navigation before sacrificing the scope statement.
- **Receipt** · Validate the delivered bytes separately from the changing state of the original files.

</details>

## What a verification record proves

A matching report and receipt establish that those output files agree. They cannot tell you whether a source changed after capture. For a consequential decision, compare the reviewed version with the current source as well. A later candidate can also pass structural checks and still fail a human review for missing meaning.

## A file list is a poor measure of coverage

A briefing could list ten files, read eight and quietly skip the two that matter. The finalizer records a status for each source. A document read completely in chunks can count as covered. A reference alone, a corrupt file or a denied read each gets a distinct status. The person relying on the briefing can then see exactly which part of the original question remains open.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Full brief — 3 of 3 included](art/first.svg)

Give the same briefing a smaller budget. A bear emoji takes four bytes in UTF-8. Then mark a note stale or remove its source. Both events change what can be carried forward.

![One byte short — 2 of 3 included](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Full brief | 3 of 3 included |
| One byte short | 2 of 3 included |
| Skip ahead | 2 of 3 included |
| Stale revision | 2 of 3 included |
| Unreadable | 1 of 3 included |
| Zero space | 0 of 3 included |

Only the UTF-8 bytes of accepted lines and their newline characters count toward this sample budget. The report itself sits outside the budget.

**Look closer.** Remove one byte from the allowance. Then restore the space and mark the source stale. Two shorter briefings can have very different causes.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "budget": 16,
  "notes": [
    [
      "Mission",
      "Resume",
      "current"
    ],
    [
      "Owner",
      "🐻",
      "current"
    ],
    [
      "Source",
      "R42",
      "current"
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Memory Core describes why a readable briefing may still point at an outdated source.

**Continue to [Memory Core](https://github.com/Quant-Grade/QG-Memory-Core)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)

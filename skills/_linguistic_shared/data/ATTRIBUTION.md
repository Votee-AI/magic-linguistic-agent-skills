# Attribution — bundled language code data

This directory bundles small public-domain / permissively-licensed language reference data so that skills consulting language metadata (Glottolog, ISO 639-3, WALS subsets, etc.) work without network access. Each file's provenance is documented here in addition to the inline header comments inside the file itself.

## `iso_639_3_snapshot.tsv`

- **Source:** SIL International — ISO 639-3 Code Tables
  - URL: https://iso639-3.sil.org/code_tables/download_tables
  - Direct file: https://iso639-3.sil.org/sites/iso639-3/files/downloads/iso-639-3.tab
- **Snapshot date:** 2026-04-23 (also documented in the file's header comment line `# snapshot_date:`)
- **Format:** TSV — 8 columns: `Id Part2b Part2t Part1 Scope Language_Type Ref_Name Comment`
- **Refresh policy:** annually; bump `snapshot_date` in the file header on refresh
- **License / terms:** SIL Language Technology Terms of Use — free redistribution with attribution
  - https://www.sil.org/resources/about/licensing
- **Use in this repo:** `linguistic-scope` and related skills look up ISO 639-3 metadata locally without hitting SIL's servers.

## Adding new bundled data

If you bundle a new reference dataset into this directory:

1. Add a header comment block to the data file itself (`# source:`, `# snapshot_date:`, `# refresh policy:`, `# license:` lines).
2. Add an entry to this `ATTRIBUTION.md` matching the structure above.
3. Verify the source license permits redistribution under the bundling target (this repo is intended to release under Apache-2.0 — see umbrella issue VOT-2098).
4. For data with non-permissive licenses (CC-BY-NC, proprietary, etc.), DO NOT bundle. Use the bring-your-own-data pattern documented in `LICENSE-DATA.md` (forthcoming via VOT-2107).

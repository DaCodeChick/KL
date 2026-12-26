# R2C — Licensing and Quarantine Assessment

## 1. Licensing evidence

No license text for any Haxial Compiler, KRE, or KLCompiler
distribution was located. The preserved directory listings
(R2-S006–S009) state only: "You must read Haxial's Software
License Agreement before using any of the following software."
Haxial ceased operations in 2009 (R2-S026). Abandoned-software
status was **not** treated as public-domain status.

Classification totals:

| Classification | Items |
|---|---|
| EXPLICIT REDISTRIBUTION PERMISSION LOCATED | 0 |
| PUBLIC DOWNLOAD PERMITTED; REDISTRIBUTION UNESTABLISHED | 1 (R2C-S001) |
| HISTORICAL FREEWARE/SHAREWARE TERMS LOCATED | 0 (KDX 1.080 shareware $30 noted via FileForum; not downloaded) |
| LICENSE TERMS INCOMPLETE | 0 |
| ACCESS RESTRICTED | 2 services (Haxial Fandom wiki, Macintosh Garden — HTTP 403) |
| LICENSING STATUS UNDETERMINED | 14 (13 distribution ZIPs + `kre-mswin.zip`) + KDX download sets |

No definitive legal conclusions are offered; evidence is
insufficient. Permission to access, download, inspect, and
redistribute were treated as distinct.

## 2. Quarantined artifact inventory

**Empty.** No historical software distribution was located or
downloaded, so `quarantine/` contains no artifacts and
`QUARANTINE-SHA256.txt` records an explicit empty inventory.
`quarantine/distributions/*` and `quarantine/extracted/*` are
gitignored (local `.gitignore` in the R2C workspace only); the
repository-wide `.gitignore` was not modified.

## 3. Git inclusion restrictions

No restricted artifact exists to stage. If a distribution is
recovered in a future phase, it must remain in quarantine and
must not be staged or committed until licensing review
establishes redistribution status.

## 4. Static inspection limitations

No executable was recovered, so no static binary inspection
(file format, version resources, imports/exports, strings)
was possible or performed. Nothing was executed under any
compatibility layer.

## 5. Owner decisions required

1. Whether to seek owner-supplied distribution material.
2. Licensing approach if a distribution is later located
   (download for local research vs. any redistribution).
3. Whether to pursue access-restricted sources (Fandom wiki,
   Macintosh Garden) through legitimate channels.

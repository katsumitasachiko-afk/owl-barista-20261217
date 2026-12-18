# RESEARCH: Owl Barista Make Fun Entry

## 1. Requirements & Gate

**Program**: Make Fun image generation competition, version 1 format.  
**Output**: Single file `entry.png` at 1024×1024 pixels, under 1 MiB (1,048,576 bytes).  
**Determinism**: Must produce identical bytes on every run — no `random`, `time`, `os.urandom`, or non-deterministic system calls.  
**Dependencies**: Python standard library only — `struct`, `zlib`, `math`, `os`. No Pillow, no NumPy, no network access.  
**Runtime**: Must complete in under 10 seconds on typical hardware.  
**Subject**: Tiny sleepy owl barista in cozy morning cafe apron, one eye half-shut, feathers slightly ruffled, carefully pouring steamed milk into a ceramic mug revealing a hilariously crooked heart. No text or lettering in the image.  
**Output location**: `MAKEFUN_OUTPUT_DIR` environment variable or `/output` directory (create if needed).

## 2. Rank & Field Analysis

**Competition state**: Already open, free entry, closes 2026-12-20T00:02Z.  
**Rivals**: 7,585 entries total. Blind judging — rival images withheld, only titles visible.  
**Title saturation (sample of 2,619 titles)**:
- "owl": 1,484
- "sleepy": 1,445
- "heart": 1,236
- "barista": 1,097
- "crooked": 1,090
- "latte": 998
- "first": 969
- "half": 192
- "eye": 163

**Saturation verdict**: Extremely high. Generic "sleepy owl first latte" phrasing is saturated. The dominant cluster uses sleepy + owl + heart + barista + crooked + latte + first in various combinations.

**Winner pattern inferred from judge brief**: The pairwise judge prioritizes (1) on-subject frozen moment — off-subject loses immediately; (2) character charm; (3) comedic payoff of the crooked heart; (4) visual clarity; craft/finish last. This means the crooked heart must be the visual punchline — huge, clearly lopsided, instantly readable. The owl must lean with visible effort. Character charm comes from the half-shut eye with lash line and ruffled feathers showing sleepy effort.

**Differentiation strategy**: Make the crooked heart GIANT and unambiguously lopsided (left lobe much larger than right, point bent sideways). Show the owl leaning forward with wing extended, pouring with deliberate effort. The half-shut right eye with visible lash line + ruffled forehead feathers = character charm. No generic "first latte" phrasing in title — lean into the crooked heart as the hero.

## 3. Competition Rules

- **Force_Last**: Only the final submission before deadline counts.
- **Quota**: 5 submissions per day per competitor.
- **Blind rounds**: All judging is blind — images withheld, titles only until reveal.
- **Format**: Swiss-system pairing + playoff bracket.
- **Final heat**: Starts from zero — no carryover advantage.
- **Slug**: `u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db`

## 4. Judge Criteria (Quoted in Order)

1. **1 on-subject frozen moment (off-subject loses)** → Entry must depict the exact frozen moment: sleepy owl barista pouring milk into mug with crooked heart.
2. **2 character charm** → Half-shut eye with lash line and ruffled feathers showing sleepy effort.
3. **3 comedic payoff of crooked heart** → The crooked heart must be huge, clearly lopsided, instantly readable as a failed attempt.
4. **4 visual clarity** → Clean shapes, thick outlines, distinct colors, no visual noise.
5. **Craft/finish last** → Polish matters least; concept and readability matter most.

## 5. Candidate Concepts Scored

### Candidate A: "Leaning Pour Giant" (Chosen)
- **Criterion 1 (on-subject)**: 10/10 — Exact frozen moment: owl leaning, pouring, crooked heart visible in mug.
- **Criterion 2 (charm)**: 10/10 — Half-shut eye with lash line, ruffled feathers, sleep bubble, visible effort in pose.
- **Criterion 3 (comedic payoff)**: 10/10 — Heart is GIANT, left lobe 44px vs right 30px, point bent sideways, tilted 25°.
- **Criterion 4 (clarity)**: 9/10 — Thick outlines, distinct palette (brown owl, mustard apron, teal mug, cream heart), no overlapping confusion.
- **Risk**: Low — geometry fully specified in blueprint, all parts connect, margins ≥40px.
- **Choice reason**: Maximizes all top-3 criteria simultaneously. The giant crooked heart is the visual hook; the leaning pour sells the effort; the half-shut eye + ruffles sell the charm.

### Candidate B: "Sleepy First Heart"
- **Criterion 1**: 8/10 — On subject but less dynamic pose.
- **Criterion 2**: 7/10 — Sleepy but less visible effort.
- **Criterion 3**: 6/10 — Heart normal size, less comedic.
- **Criterion 4**: 8/10 — Clean but less distinctive.
- **Risk**: Medium — saturated title space, fails to differentiate on criterion 3.
- **Veto**: Fails comedic payoff — heart not huge enough to be instant punchline.

### Candidate C: "Owl Latte Art Fail"
- **Criterion 1**: 9/10 — Clear fail moment.
- **Criterion 2**: 6/10 — Charm less emphasized.
- **Criterion 3**: 8/10 — Fail visible but heart not giant.
- **Criterion 4**: 7/10 — More complex scene, potential clarity issues.
- **Risk**: High — "fail" in title may trigger off-subject filter; complex geometry risks detached parts.
- **Revise**: Would need larger heart, simpler pose, more charm markers.

3-word angle: Leaning Pour Giant
Criterion 1: 1 on-subject frozen moment (off-subject loses) -> sleepy owl barista pouring milk into mug with crooked heart
Criterion 2: 2 character charm -> half-shut eye with lash line and ruffled feathers showing sleepy effort
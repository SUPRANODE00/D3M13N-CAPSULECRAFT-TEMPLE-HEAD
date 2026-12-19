# Student Module 1 — Dual-State Digital Twin Architecture

**Attribution:** Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT
**Format:** Academic module & lab exercises · All data SIMULATED · `external_actions_enabled=false`

Flow: **Step 1 Physical Reference → Step 2 Virtual Simulation → Step 3 Student Curriculum**

## 1. Foundations & State Table

Principal State (+) vs. Representative Agent (−).

| | Principal State (+) | Representative Agent (−) |
|---|---|---|
| Role | Physical reference, source of truth | Synchronized virtual mirror, shadow twin |
| Node | Person-as-Node, Node-as-Antenna | Temple Head, Agent Module |
| Realm | Physical Earth, Radius Sweep | Subzero / Shadow Realm |
| Writes | Single writer of authoritative state | Read-model replica, never overwrites |

Exercise: in the console, grant consent, run one Alife tick, and record how the sync state changes. Withdraw consent and observe the purge.

## 2. Radius Sweep Mechanics

Spatial filtering, coordinate mapping, and telemetry ingestion.

- Move the Radius Sweep slider (50–1000 m) and observe the geofence ellipse on the Projecting Plane.
- Convert Cartesian (X, Y, Z) to spherical (r, θ, φ) at Origin; Z is the zenith-axis. Try (0, 0, 1.778): r = 1.778, θ = 0°.
- Discuss: why does the Representative Agent only mirror what falls inside the sweep?

## 3. Student Lab & Schema

JSON telemetry packet & geofence verification.

```json
{
  "schema": "capsulecraft.telemetry.v0.1",
  "node_id": "node_01",
  "polarity": "+",
  "radius_sweep_m": 500,
  "coords_spherical": { "r": 1.778, "theta_deg": 0, "phi_deg": 0 },
  "consent_granted": false,
  "data_state": "SIMULATED"
}
```

Lab tasks:
1. Export the JSON packet from the console and identify every field's dialect (Capsulecraft term → developer term).
2. Backbone: render stacks m=0..3, find cell `B-9·0·m3·T1`, and explain sign, digit, bit, stack, and tunnel parity.
3. Alphabet: convert your first name to letter B-codes (A=1…Z=26, digital root 1–9) and compute the digital-root sum.
4. Run `node --test tests/backbone.test.mjs` and explain what each test protects.

## 4. Module 1 Assessment & Practice

1. Which state is the single writer of authoritative state? *(Principal State (+))*
2. What does the supplemental bit read at the zero node, and why? *(0/1 — zero-adaptive, both sides of the fold)*
3. A cell sits at digit +7, stack m=5. Write its B-code. *(`B+7·1·m5·T1`)*
4. Letter Z: value and backbone digit? *(26 → digital root 8)*
5. Why is “infinite stacks m” not an infinite-energy claim? *(Unbounded addressing, finite render/compute window; model accounting only)*
6. What happens to in-tab telemetry when consent is withdrawn? *(Purged; streams fail closed)*

Boundaries: simulated/educational only; no real tracking, identification, PHI, or external action.

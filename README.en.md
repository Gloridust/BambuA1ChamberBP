# BambuA1ChamberBP · Wooden enclosure for the Bambu Lab A1

[中文](README.md) | **English**

A frame of 30×40 spruce or pine strips with a flat wooden base, 3 mm or 4 mm clear twin-wall polycarbonate panels on the other five sides and a hinged front door, built for the Bambu Lab A1 (not the mini).

- **Interactive 3D model:** [`docs/index.html`](docs/index.html). Live at <https://gloridust.github.io/BambuA1ChamberBP/> (GitHub Pages), or open the local file in a browser. You can open the door, explode the model, step through the assembly and tap any part for its spec. Changing a frame size recalculates the BOM and the clearance checks. The page has a 中文 / EN switch.
- **3D assembly animation:** [`docs/assembly.html`](docs/assembly.html), live at <https://gloridust.github.io/BambuA1ChamberBP/assembly.html>. Walks through the manual's nine steps shot by shot: where to mark and drill (red rings = Ø3 pilot holes in the wood, blue = Ø6 panel holes, purple = Ø50 cable holes), where the PVA glue goes (yellow) and where no glue may go, with dimensions and drilling / screwing animations. Pause, scrub the timeline, or let it stop after each step; Chinese and English. Video version (MP4, about 8 min): [English](docs/video/A1-enclosure-assembly-en.mp4) / [中文](docs/video/A1-enclosure-assembly-zh.mp4).
- **Shopping list:** [`bom.en.csv`](bom.en.csv) (English) or [`bom.csv`](bom.csv) (Chinese). Both open in Excel or Numbers.
- **Assembly manual (PDF, 13 pages, illustrated):** [English](docs/drawings/A1-enclosure-manual-en.pdf) / [中文](docs/drawings/A1-enclosure-manual-zh.pdf). Parts check, tools, nine illustrated steps (drill panels → frame → panels → door → hinges and latches → fit the A1), use and care.
- **Timber drawings (PDF, 5 sheets, ready for the timber shop):** [English](docs/drawings/A1-enclosure-drawings-en.pdf) / [中文](docs/drawings/A1-enclosure-drawings-zh.pdf). Plain-strip version: the shop only cuts to length, no grooves. Cut list, assembly views, door frame and fixing details, panel holes.
- Optional rebate-and-bead drawings (needs a router, or a joinery shop that can cut stopped rebates): [English](docs/drawings/A1-enclosure-drawings-rebate-en.pdf) / [中文](docs/drawings/A1-enclosure-drawings-rebate-zh.pdf).

> Bambu Lab does not recommend enclosing the A1. This enclosure is for dust, noise, drafts and pets. For PLA, keep the inside below 35 °C by running the exhaust fan or leaving the door ajar. The A1 is not well suited to ABS or ASA.

---

## 1. Review of the original plan

Original plan: 650×650×15 base, four 30×40×600 posts, a top frame of 2 × 640 + 2 × 580, four 640×630 clear panels, a 646×646 top panel, and a door made from a single clear panel on hinges.

| # | Problem | Effect | Change |
|---|---|---|---|
| 1 | **Not deep enough:** inner depth 640 − 2×30 = 580 mm | The A1 bed sweeps about 545 mm front to back (it reaches about 80 mm past the front of the base). That leaves about 17 mm at each end, and the power cable plugs in at the back | Frame depth **700**, inner depth 640, about 47 mm clearance front and back |
| 2 | **No bottom frame** | The bottom edges of the panels and the door have no wood to fix or seal against, so the 3 mm sheets bow out and leak air. The posts only hold by screws into the 15 mm base | Add a **bottom frame** identical to the top frame (4 strips) |
| 3 | **Heights don't match** | With the 30×40 top frame on edge, the frame is 600 + 40 = 640 tall, but the panels are 630 | Frame 680 tall (40 bottom frame + 600 post + 40 top frame); side and back panels 680 |
| 4 | **Door is a single 3 mm sheet** | A sheet about 646×640 sags noticeably, and M3 hinge bolts straight through acrylic crack the holes | **Framed door:** 30×40 frame with the panel on it, so hinges and magnets screw into wood |
| 5 | **4.5 mm panel holes** | Acrylic and PC expand about 10× more than wood. A 700 mm panel grows about 1.5 mm over a 30 °C rise. An ST4 screw in a 4.5 mm hole has almost no room, so the panel cracks at the holes | **Ø6** holes with 18 mm OD large flat washers |
| 6 | **Surface magnetic catch** | The catch is thick enough to hold the door off the seal | **Two latches** on the door's right side, mounted on the side faces like the hinges; they just screw on (see the end of section 4) |
| 7 | **No cable entry or heat exhaust** | The power cable and the AMS lite's PTFE tube and cable have no way in | Ø50 brush grommets in the back and top panels; optional 120 mm exhaust fan |

Two more recommendations:

- **The panels are 4 mm clear twin-wall PC ("sunlight board").** It is much cheaper than solid PC or acrylic and lets plenty of light through; ask for the clear colour, not opal or tinted. The downside is a slightly blurry view with faint vertical ribs, so open the door to look closely at a print. It is hollow, so fix it with large washers, do not overtighten, and seal the cut ends (section 4). For a sharper view, only the door can be swapped for 3 mm clear solid sheet of the same size.
- **Keep the AMS lite outside, on the right.** It doesn't fit inside, and a 3 mm top panel can't carry it with four spools. The door opens to the left, so leave room on that side.

---

## 2. Revised dimensions

| Item | Size (mm) |
|---|---|
| Frame (outside of the wood) | 640 W × 700 D × 680 H |
| Inside clear space | W 580 · D 640 · H 640 (base to underside of the top frame) |
| Finished size | about 650 × 741 (with door) × 708 (with feet and top panel) |
| A1 clearance | about 98 each side (385 body), about 47 front and back (545 bed travel), about 210 on top |
| Door swing | 646 wide; fully open it needs about 650 to the left or in front |

Placement: centre the A1 with its front feet at least 90 mm from the inside of the front frame.

### Options: filament feed and power entry

Switch these at the top of the Controls tab in the 3D model; the model, checks and BOM update together.

**Filament feed**

| Option | Posts | Inner height | Total height | Notes |
|---|---|---|---|---|
| AMS lite outside (default) | 600 | 640 | 708 | AMS lite on the right outside; PTFE tube and cable through a Ø50 grommet in the top |
| Stock spool on top | **680** | 720 | 788 | The stock holder sits on top of the printer, making it about 630 mm tall (430 body + ~200 spool). With 600 mm posts the inside is only 640 mm tall, leaving about 10 mm above the spool, too little to lift it off. No top grommet needed |
| Spool stand outside | 600 | 640 | 708 | Desktop spool stand to the right; PTFE tube through the top grommet; change spools without opening the door |

For the stock-spool-on-top option, change only these lines of the default BOM:

| # | Part | Change to | Qty |
|---|---|---|---|
| A | Post | 30×40×**680** | 4 |
| D | Door stile | 30×40×**763** | 2 |
| P1 | Side panel | 700×**760** | 2 |
| P2 | Back panel | 646×**760** | 1 |
| P4 | Door panel | 646×**763** | 1 |
| P3 | Top panel | 646×703, **no grommet hole** | 1 |
| H3 / H4 | Panel screws / washers | 88 holes, buy **110** of each | |
| O10 | Brush grommet (optional) | Back panel only | 1 |

Strips total about 10.5 m, still six 2 m lengths: `763+763` · `680+680+566` ×2 · `640+640+640` ×2 · `640+640`.

**Power entry** (both at the back right, near the A1's power socket)

| Option | How | Best for |
|---|---|---|
| Hole in back panel (default) | Ø50 hole in the lower right of the back panel with a brush grommet, centre about 120 mm above the desk | Cut it yourself with a Ø50 hole cutter; no woodwork |
| Notch in bottom rail | Cut a 60×25 mm notch under the bottom back rail (two saw cuts, chisel out the middle) and a matching notch in the back panel edge; seal with a brush strip. Unplug the cable at the A1 end to thread it through | Easier if you're cutting the wood yourself; no round hole in the panel |

---

## 3. Final BOM

### 1. Wood (30×40 kiln-dried spruce or pine, planed four sides, cut to ±1 mm; the shop only cuts to length)

| # | Part | Size | Qty | Notes |
|---|---|---|---|---|
| A | Post | 30×40×600 | 4 | 30 mm face to front/back; stands on the bottom frame |
| B | Top/bottom frame, front & back rail | 30×40×640 | 4 | Full length, 40 mm on edge |
| C | Top/bottom frame, side rail | 30×40×640 | 4 | Fits between the front and back rails |
| D | Door stile | 30×40×683 | 2 | 40 mm face to the front, full height |
| E | Door rail | 30×40×566 | 2 | Fits between the stiles |
| F | Base board | Solid-wood panel or plywood 650×705×15 | 1 | Bottom frame screwed on from below with 4×40 screws |

The strips add up to about **10.0 m**. Cutting plan on 2 m stock (3 mm kerf), 6 lengths:

```
#1  640 | 640 | 640
#2  640 | 640 | 640
#3  683 | 683 | 600
#4  640 | 640 | 600
#5  600 | 600 | 566
#6  566
```

### 2. Clear panels (2–4 mm clear twin-wall polycarbonate, "sunlight board")

The timber sizes do not change, and the panel sizes are exactly the same as for a 3 mm sheet; any thickness from 2 to 4 mm works: 3–4 mm is best and stiffer; 2 mm also works but is softer, so the large washers are a must and the screws must not be overtightened. The screws are the same.

| # | Part | Size | Qty | Channel direction | Holes |
|---|---|---|---|---|---|
| P1 | Side panel (L/R) | 700×680 | 2 | Along 680 (vertical) | 16 each |
| P2 | Back panel | 646×680 | 1 | Along 680 (vertical) | 16 + Ø50 grommet (lower right); optional Ø116 fan hole (upper left) |
| P3 | Top panel | 646×703 | 1 | Along 703 (front to back) | 16 + Ø50 grommet (back right) |
| P4 | Door panel | 646×683 | 1 | Along 683 (vertical) | 16; drill the handle holes once you have the handle |

When ordering:

- **2–4 mm clear twin-wall PC**, clear colour (not opal or tinted); a UV-coated one lasts longer.
- **Channel direction as in the table:** vertical for the side, back and door panels, front to back for the top. Ask the supplier to cut them that way.
- Size tolerance ±1 mm, protective film left on. Edges do not need polishing.
- **Do not ask the supplier to drill; just have them cut the sheets.** You drill the holes yourself: **Ø6, 15 mm from the edge, no more than 175 mm apart** (5 holes per edge, corners shared); steps in section 5, "Drilling the twin-wall sheet yourself".
- Optional: aluminium foil tape on the two edges where the channels are open (see O8), to keep dust out.
- 6 mm sheet also works; use 4×30 pan-head screws.
- About 1 mm of mismatch at the panel edges is normal: the sheet thickness differs from the 3 mm it was drawn for, and it makes no practical difference.

### 3. Hardware (only 6 items are essential)

"Wood screws" are metal screws made for driving into wood. Search for names like "countersunk self-tapping wood screw 4×60"; zinc-plated or stainless both work. Hinges and latches usually come with their own screws.

| # | Part | Spec | Qty | Use |
|---|---|---|---|---|
| H1 | Butt hinge (screws included) | 2 in (50 mm) | 3 | Door left side, with the screws supplied |
| H2 | Toggle latch (screws included) | Small flat latch, about 40–60 mm long | 2 | Door right side, with the screws supplied |
| H3 | Pan-head wood screw | 4×12 | 100 | Panels (80 holes plus spares); 4×14 for 4 mm sheet |
| H4 | M6 large flat washer | 6.4×18×1.6 (18 mm OD) | 100 | With H3; spreads the load so the hollow sheet is not crushed |
| H5 | Countersunk wood screw | 4×60 | 50 | Frame corners 16 + posts 16 + door frame 8; one size for all |
| H6 | Countersunk wood screw | 4×40 | 16 | Frame to base, from below |

### 4. Glue

| # | Part | Spec | Qty | Use |
|---|---|---|---|---|
| G1 | PVA wood glue | Small bottle | 1 | All wood-to-wood joints |

### 5. Optional (works without them)

| # | Part | Spec | Qty | Use |
|---|---|---|---|---|
| O1 | 120 mm fan + guard | 5 V USB, speed control | 1 | Back panel, upper left; run it for PLA |
| O2 | Thermo-hygrometer | Digital | 1 | Above 35 °C inside, run the fan or open the door |
| O3 | Activated carbon filter | 120×120 | 1 | On the fan outlet |
| O4 | LED strip | 5 V, 1 m | 1 | Inside the top frame |
| O6 | L bracket | 40×40, screws included | 8 | Inside the post-to-frame joints for a stiffer frame |
| O7 | Single-sided EVA foam tape | 3×10 mm | 20 m | Door seal + panel gaskets; keeps dust out better |
| O8 | Aluminium foil tape | 48 mm × 10 m | 1 roll | Seals the twin-wall cut ends |
| O9 | Neutral-cure clear silicone | 300 ml + gun | 1 | Fills corner and bottom-edge gaps |
| O10 | Brush grommet | Ø50 | 2 | Neat edge on the cable holes |
| O12 | Handle | Small, screws included | 1 | Optional; you can open the door by its edge |
| O13 | Rubber foot | Ø30 | 4 | Under the base corners |

Tools: drill, Ø3 and Ø6 bits, Ø50 hole cutter (cable holes), Phillips screwdriver, tape measure and square, 2 F-clamps.

Compared with the original BOM: strips go from 4.8 m to about 10 m (bottom frame and door frame added). The hardware is now 6 items plus PVA glue; magnets, epoxy, brackets, foam, tape, silicone, grommets, handle and feet are all optional.

---

## 4. How everything is fixed: where screws and glue go

The plain-strip version has no grooves, so everything is held by screws. Glue is used only on wood-to-wood joints; **the twin-wall panels are not glued**.

| Joint | Fixed with | Notes |
|---|---|---|
| Frame joints (corners, posts, door corners) | PVA glue + 4×60 countersunk wood screws | Glue every joint, then two screws; pre-drill Ø3 |
| Bottom frame → base | 4×40 countersunk wood screws | Four per side; turn the frame upside down, lay the base on it and screw from above |
| Twin-wall panels → frame | 4×12 pan-head screws + M6 large washers | **No glue.** The Ø6 hole is 2 mm larger than the screw to allow for expansion; stop when the washer seats |
| Hinges (door left side) | Screws supplied with the hinges | Through the side panel into the post |
| Latches (door right side) | Screws supplied with the latches | See the end of this section |
| Optional: door seal, panel gaskets | Self-adhesive foam tape 3×10 | Keeps dust out better |
| Optional: cut ends, gaps | Foil tape; neutral-cure clear silicone | Seals and fills only, carries no load |

### Why the panels are not glued

**Screws with large washers hold the panels; glue is used only on wood-to-wood joints. Do not glue a panel flat onto the frame.** PC expands about 10× more than wood, so a glued panel warps or cracks at the glue line and the holes.

**Twin-wall sheet is hollow, so three things matter:**
1. **Large washers, and do not overtighten.** Stop as soon as the washer seats, then back off a quarter turn. Overtightening crushes the top skin and the collapsed channel shows as a wrinkle.
2. **Channels run the way the table says.** Loads then go along the tubes and the sheet does not buckle.
3. **(Optional) seal the cut ends.** The two cut edges across the channels are open. Tape them with aluminium foil tape before fitting so dust and insects stay out: the top and bottom edges of the side, back and door panels and the front and back edges of the top panel, about 6.7 m in all. The channels exposed inside drilled holes can be left; the box is dry.

| Option | Verdict | How |
|---|---|---|
| Single-sided EVA foam tape, 3×10 | ✅ Optional | Stick it on the outer faces of the frame as a gasket, press the panel on and fix with 4×16 pan-head screws and large washers. Removable, sealed, and it absorbs expansion |
| Neutral-cure clear silicone | ✅ Use | Only for corner and bottom-edge gaps. It stays flexible and is safe on PC sheet |
| MS polymer adhesive / VHB foam tape | ⚠️ OK | Helps if you want fewer screws, but keep the screws at the corners and mid-edges |
| Cyanoacrylate (super glue) | ❌ Avoid | Fogs and stress-cracks PC |
| Acetoxy (acid-cure) silicone | ❌ Avoid | Releases acetic acid as it cures, which crazes PC |
| Solvent contact cement | ❌ Avoid | The solvent etches the surface |
| Rigid epoxy over large areas | ❌ Avoid | Too stiff; cracks the panel as it expands |

Driving the screws: start at the middle hole of each edge and work outward. Stop when the washer seats, then back every screw off about a quarter turn so the panel can slide in its Ø6 holes.

### Optional: rebate + bead (router needed)

> This method is designed for 3 mm solid clear sheet (4 mm deep rebate, panel flush with the wood). It **does not suit 4 mm twin-wall sheet** and is not the set of timber sizes already ordered. Use it only if you switch to solid sheet.

Most timber yards only cut to length and cannot cut stopped rebates, so the default is the plain-strip, screwed-on build above. This method is for anyone with a router or a joinery shop. Neither method glues the panels. Switch between them on the Controls tab of the 3D model.

| | Screwed on (default, plain strips) | Rebate + bead (optional, router needed) |
|---|---|---|
| How | Panel lies on the outer face of the frame, fixed through Ø6 holes with 4×12 pan-head screws and large washers (foam tape optional) | A 10 × 4 mm rebate along the inner edge of each opening; the panel sits in it flush with the frame, held by 20×5 wooden beads screwed into the wood |
| Holes in panels | Yes, 16 per panel | None, so nothing can crack at a hole |
| Room to expand | Ø6 holes give each screw ±1 mm | 2 mm gap all round; the panel moves freely |
| Tools | Drill | Router with a rebate bit, or have the timber shop cut the rebates |
| Replacing a panel | Unscrew it | Remove the beads |
| Look | Panel edges exposed | Panel flush with the frame, edges hidden by beads |

**Where the rebates go** (always the edge facing the opening, 10 wide × 4 deep):

| Part | Face with the rebate |
|---|---|
| A Post | Side face (side panel); back posts also the back face (back panel) |
| B Front/back rail | Bottom back rail: top edge of the outer face. Top back rail: bottom edge of the outer face. Top front and back rails: inner edge of the top face (top panel) |
| C Side rail | Bottom side rails: top edge of the outer face. Top side rails: bottom edge of the outer face + inner edge of the top face |
| D / E Door frame | Inner edge of the front face |

**BOM changes for the rebate version** (frame 640×700, posts 600):

| # | Part | Change to | Qty |
|---|---|---|---|
| D | Door stile | 30×40×**680** | 2 |
| E | Door rail | 30×40×**560** | 2 |
| G | Glazing bead (new) | Solid wood 20×5, about 12.4 m in total (buy 7 × 2 m) | |
| P1 | Side panel | **636×616**, no screw holes | 2 |
| P2 | Back panel | **596×616**, Ø50 grommet hole only | 1 |
| P3 | Top panel | **596×656**, Ø50 grommet hole only | 1 |
| P4 | Door panel | **576×616**, no holes | 1 |
| H2 | Hinge screws | 3.5×**25** (straight into the post) | 20 |
| H3 | Bead screws | Countersunk wood screw **3×16**, about 106, buy 120 | 120 |
| H4 | Large flat washers | Not needed | 0 |
| G1 | Door seal foam | 3×10, door seal only | 5 m |
| G5 | Rebate bedding foam (new) | Single-sided EVA **1×8 mm** on the rebate floor | 15 m |

The door becomes as wide as the frame (640) because the side panels no longer stand proud of it. Finished size about 650 × 743 (with door) × 710 mm.

### Fitting the latches

Two latches go on the door's right side, mounted on the side faces like the hinges (the door's right edge and the right side panel lie in the same plane):

1. **Height:** about 260 mm and 420 mm up (centres). These clear the screws on the front edge of the right side panel (at 177.5, 340 and 502.5 mm).
2. **Body (the half with the lever):** on the outside of the right side panel near its front edge, screwed through the sheet into the front-right post behind it. Drill a clearance hole in the sheet first, then a Ø2.5 pilot hole in the wood.
3. **Hook:** on the side of the door's right stile (the door's 30 mm right edge). Close the door, hook the lever over it, mark the position, then screw it on.
4. **Adjust:** when latched the door should press against the frame; if it is loose, move the hook 1–2 mm back.

If the screws supplied with the latch are shorter than 16 mm, use 4×16 countersunk wood screws for the body so they get through the sheet into the post.

### Screw positions: keeping screws from hitting each other

The strips are only 30 mm thick. At each corner there are frame screws and post screws, and two or three panels screw into the same strip from different sides. Placed at random, the screws meet inside the wood (with 4×25 panel screws there were more than 40 such clashes). Placed as below, none do:

- **Short panel screws, 4×12** (2–3 mm sheet; 4×14 for 4 mm sheet; add 3 mm if you use foam tape). They bite about 9 mm, staying in the outer layer of the strip, and the pilot holes are only 10 mm deep.
- **Frame corners (B into C):** two screws on the centre line of C's end (15 mm from the side face), 22 and 32 mm from the frame's outer face (the bottom face for the bottom frame, the top face for the top frame).
- **Posts (up or down into the post end):** two screws diagonally apart, one 8 mm from the side face and 22 mm from the front (or back) face, the other 22 mm from the side face and 8 mm from the front (or back) face.
- **Base to frame (4×40):** four per side on the strip's centre line, between two panel holes, at least 80 mm from the corners.
- **Door corners (D into E):** two screws on the centre line of the stile's edge (15 mm from the door's front face).
- Drive every countersunk screw slightly below the surface. The bottom of the bottom frame, the top of the top frame and the outer faces of the rails are covered by the base or a panel, and a proud head stops the panel lying flat.

---

## 5. Assembly order

The Assembly tab in the 3D model shows each step.

1. **Base:** set the 650×705 base board aside, flat (optional: rubber feet under the corners). The frame goes on in step 4.
2. **Bottom frame:** make a rectangle from four 640 strips, front and back rails full width, side rails between them. Glue each corner and drive two 4×60 screws (pre-drill Ø3; positions under "Screw positions" above). Do not fix it to the base yet: the post screws go in from underneath.
3. **Posts:** set the bottom frame on two battens so its underside is clear. Stand the four 600 posts on the corners, 30 mm faces to the front and back. Drive two 4×60 screws per post up through the frame into the post end, diagonally apart (see "Screw positions"). The posts wobble at this stage: have someone hold them while you fit the top frame, or tack a temporary diagonal batten on. Optional: an L bracket on the inside.
4. **Top frame:** build it like the bottom frame, set it on the posts and screw down with 4×60. Before tightening, check that the diagonals differ by no more than 2 mm. Then turn the frame upside down (top frame on the floor) and lay the base on it, also upside down: flush at the front, 5 mm in at the sides and back. Drill Ø3 from above and drive 4×40, four per side, so you never have to work under the base. Turn it the right way up.
5. **Side and back panels:** drill the sheets first (see "Drilling the twin-wall sheet yourself" below; optional: foil tape on the cut ends and foam tape on the frame). Stand each sheet on the 5 mm of base that sticks out, line it up, drill pilot holes about 10 mm into the wood through the Ø6 holes and fix with 4×12 pan-head screws and M6 large washers, channels vertical. The back panel covers the rear edges of the side panels. Leave the middle hole on the front edge of the left side panel (about 340 mm up) empty: the middle hinge covers it in step 8.
6. **Top panel:** fix it the same way, covering the top edges of the side and back panels. Optional: fill the corner gaps with neutral-cure silicone.
7. **Door:** stiles full height, rails between them; glue, screw with 4×60 and check the diagonals. Fix the door panel to the front of the frame with 4×12 pan-head screws and M6 large washers; it also keeps the frame square.
8. **Hinges and latches:** three butt hinges on the left, centred 90, 341.5 and 593 mm up, with the screws supplied; both leaves lie on the left side face when the door is closed (pin on the front-left outer corner; the door opens to about 180°), and the middle hinge covers the empty hole on the left side panel's front edge. Two latches on the right, see the end of section 4. Optional: door seal on the front frame and a handle.
9. **Place the A1 and route cables:** centre the A1 with its front feet at least 90 mm from the inside of the front frame. Run the power cable through the back grommet. Keep the AMS lite outside on the right and bring its PTFE tube and cable in through the top grommet.

Tips:

- Use kiln-dried spruce or pine (8–12 % moisture) with straight grain and few knots. Pre-drill Ø3 pilot holes for every wood screw, especially near strip ends, and stop as soon as the parts pull tight. Paulownia also works but holds screws poorly.
- Drill the sheet holes yourself; steps are under "Drilling the twin-wall sheet yourself" below.

### Drilling the twin-wall sheet yourself (before assembly)

The supplier only cuts the sheets; you drill the holes. An ordinary drill with a Ø6 bit is enough.

1. **Mark:** leave the protective film on and mark the holes on it: centres 15 mm from the edge, no more than 175 mm apart, 5 per edge with the corners shared, 16 in all. The pitch for each panel is on sheet 5 of the drawings (167.5 / 162.5 and so on).
2. **Drill:** lay the sheet flat on scrap wood and hold or clamp it down. Use the Ø6 bit at low speed with light pressure. Clamping stops the thin walls chattering and cracking. Leave the film on.
3. **Align:** set the sheet on the frame (fit the foam tape first if you use it), then drill a Ø3 pilot hole about 10 mm deep (tape on the bit as a depth mark) into the wood through each Ø6 hole. The screws are then sure to meet the wood.
4. **Screw:** 4×12 pan-head screw with an M6 large washer (peel or cut the outer film back around each hole first, or the washer traps it), from the middle of each edge outward; stop as soon as the washer seats, then back off a quarter turn.
5. **Grommet holes:** one Ø50 hole each in the back and top panels, with a Ø50 hole cutter or hole saw. Drill a small Ø6 centre hole first as a guide. Optional: fit a brush grommet.
6. **Fan hole (optional):** a Ø116 hole is hard to cut by hand; skip the fan or use a jigsaw.

Drill and fit one panel at a time: side and back panels first, then the top and the door.

---

## 6. Files

| File | Contents |
|---|---|
| `docs/index.html` | Interactive three.js model, Chinese and English (parametric: frame width, depth, post height) |
| `docs/assembly.html` | three.js 3D assembly animation: nine steps shot by shot, showing hole positions, glue and screw order, Chinese and English |
| `docs/video/*.mp4` | Video version of the animation (English / Chinese), rendered frame by frame with `node drawings/record.js en` / `zh` (needs Playwright + ffmpeg) |
| `bom.en.csv` / `bom.csv` | Final BOM in English / Chinese (default size 640×700×600) |
| `docs/drawings/A1-enclosure-drawings-*.pdf` | Timber drawings (plain-strip version, default), English / Chinese |
| `docs/drawings/A1-enclosure-drawings-rebate-*.pdf` | Rebate-and-bead drawings (optional) |
| `drawings/build.js` | Drawing generator: `node drawings/build.js` (needs Playwright + Chromium) |

# Magasin Newsletter - ASCII Art Design Document

## Terminal Display Parameters
- Width: 90 columns (content area), with padding for ~100 col terminal
- Font: monospace (Courier New, 'Cascadia Mono', 'JetBrains Mono', monospace)
- Background: #0a0a0a (near-black)
- Base text: #c0c0c0 (silver/light gray)
- Line height: 1.4 for readability

---

## Color Scheme (CSS Classes)

```css
/* --- COLOR PALETTE --- */
.green       { color: #25BD65; }   /* Primary accent - Magasin green */
.bright-green{ color: #3DFF8A; }   /* Highlighted accent */
.dim         { color: #555555; }   /* Muted / decorative lines */
.white       { color: #f0f0f0; }   /* Headers, emphasis */
.gold        { color: #D4A843; }   /* Price tags, special callouts */
.pink        { color: #E8789A; }   /* Fashion accent / hearts */
.cyan        { color: #5BC4BF; }   /* Links, interactive elements */
.red         { color: #C44040; }   /* Alert / weather temp */
.magenta     { color: #B266CC; }   /* Prince / luxury references */
.bold        { font-weight: bold; }
.blink-slow  { animation: blink 2s step-start infinite; } /* use sparingly */
```

---

## 1. TOP BANNER / LOGO SECTION

The outermost frame wraps the whole page. The logo is the hero element.

### Full-Width Top Border
```
class="dim"
════════════════════════════════════════════════════════════════════════════════════════
```

### Magasin Logo (Large, centered)
```
class="green bold"
    ___  ___                        _
    |  \/  |                       (_)
    | .  . | __ _  __ _  __ _ ___  _ _ __
    | |\/| |/ _` |/ _` |/ _` / __|| | '_ \
    | |  | | (_| | (_| | (_| \__ \| | | | |
    \_|  |_/\__,_|\__, |\__,_|___/|_|_| |_|
                   __/ |
                  |___/
```

### Tagline (centered beneath logo)
```
class="dim"
             - - - - - - - - - - - - - - - - - - -
class="white"
              It's a store. It's a magazine.
class="green"
            (It's a fashion shopping newsletter.)
class="dim"
             - - - - - - - - - - - - - - - - - - -
```

### Decorative Hanger Line (beneath tagline)
```
class="dim"
         _.-._.-._.-._.-._.-._.-._.-._.-._.-._.-._.-._.-.
        |                                               |
        `---. .---. .---. .---. .---. .---. .---. .---'
             |     |     |     |     |     |     |
             V     V     V     V     V     V     V
```

---

## 2. ISSUE HEADER / ARTICLE TITLE

### Issue Number & Title Block
```
class="dim"
  ╔══════════════════════════════════════════════════════════════════════════════╗
  ║                                                                            ║
class="gold bold" (centered inside box)
  ║                    # 4 5 2                                                 ║
class="white bold" (centered inside box)
  ║           NYFW  DAYS  4  +  5   /   FASHION'S  STRANGE  ADDICTION          ║
  ║                                                                            ║
class="dim"
  ╚══════════════════════════════════════════════════════════════════════════════╝
```

### Subtitle / Teaser Line
```
class="cyan"
   Prince's $27,000 Versace walking stick  *  newsletter shoes  *  circuit boards
```

### Author & Date Bar
```
class="dim"
  ┌──────────────────────────────────────────────────────────────────────────────┐
class="white"                                          class="dim"
  │  laura reilly                                          Feb 15, 2026         │
  └──────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. WEATHER WIDGET

A small boxed element, right-aligned or centered.

```
class="dim" for border, class="red" for temp, class="white" for city
         ┌─────────────────────────┐
         │   NEW YORK CITY         │
         │                         │
         │      .-~~~-.            │
         │    .~       ~.          │
         │   (  CLOUDY   )         │
         │    `~.     .~'          │
         │       `-~-'             │
         │                         │
         │      39 F               │  <-- "39" in class="red bold", "F" in dim
         │                         │
         │   ~ wind from the NW ~  │
         └─────────────────────────┘
```

---

## 4. SECTION DIVIDERS

### Style A: Scissors Cut Line
```
class="dim"
  - - - - - - - - - - - ->8- - - - - - - - - - - - - - - - - - - - - - - - - -
```
(The `>8` is the scissors, class="green")

### Style B: Decorative Runway Divider
```
class="dim"
  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                              * * * * *
  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
```
(Stars in class="gold")

### Style C: Box-Drawing Section Header
```
class="dim"                        class="green bold"
  ├──────────────────────── SECTION TITLE ────────────────────────┤
```

### Style D: Thin Rule
```
class="dim"
  ──────────────────────────────────────────────────────────────────────────────
```

### Style E: Dotted Ticker
```
class="dim"
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

---

## 5. FASHION SHOW ITINERARY / TIMELINE

### Timeline Header
```
class="green bold"
  ├──────────────────────── FASHION WEEK ITINERARY ────────────────────────┤
```

### Timeline Layout (vertical bar on left)
```
class="gold bold"          class="white"                     class="dim"
  ┌─────────────┐
  │  FEB 13 THU │
  └──────┬──────┘
         │
         ├──  10:00 AM  ──  Proenza Schouler ........................ NYFW
         │
         ├──  12:00 PM  ──  Tory Burch .............................. NYFW
         │
         ├──   2:00 PM  ──  Carolina Herrera ........................ NYFW
         │
         ├──   4:00 PM  ──  Tommy Hilfiger .......................... NYFW
         │
         ├──   6:00 PM  ──  Thom Browne ............................. NYFW
         │
         ├──   8:00 PM  ──  Marc Jacobs ............................. NYFW
         │
  ┌─────────────┐
  │  FEB 14 FRI │
  └──────┬──────┘
         │
         ├──  10:00 AM  ──  Michael Kors ............................ NYFW
         │
         ├──  11:00 AM  ──  Oscar de la Renta ....................... NYFW
         │
         ├──   1:00 PM  ──  Ralph Lauren ............................ NYFW
         │
         ├──   3:00 PM  ──  Anna Sui ................................ NYFW
         │
         ├──   7:00 PM  ──  Prabal Gurung ........................... NYFW
         │
         V
```

Color notes: Date boxes in `gold`, times in `green`, brand names in `white bold`, dots and "NYFW" in `dim`.

---

## 6. FASHION FIGURE / RUNWAY SILHOUETTE

### Walking Figure (centered, large)

```
class="green"
                                    O
                                   /|\
                                  / | \
                                 /  |  \
                                  __|__
                                 /     \
                                /       \
                               |  LOOKS  |
                               |  FROM   |
                               |   THE   |
                               | RUNWAY  |
                                \_______/
                                 |     |
                                 |     |
                                / \   / \
                               /   \ /   \
                              '     V     `
```

### Alternate: Stylized Fashion Silhouette with Dress

```
class="green"
                                   ,;,
                                  (o o)
                               ooO--(_)--Ooo
                                  \   /
                                   | |
                                 .'   `.
                               .'  / \  `.
                             .'   /   \   `.
                           .'    /     \    `.
                          '----./       \.----'
                               |         |
                               |         |
                               |         |
                              /           \
                             /             \
                            '               `
```

### Small Fashion Figure (for inline use)

```
class="green"
     O
    -|-
    / \
```

### Mannequin on Stand

```
class="dim"
                                    O
                                   /|\
                                  / | \
                                 /  |  \
                                /   |   \
                               / .--+--.  \
                              |  |     |  |
                              |  |     |  |
                               \ |     | /
                                `|     |'
                                 |     |
                                 |     |
                                _|     |_
                               |_________|
                                   |||
                              _____|_|_____
                             |_____________|
```

---

## 7. OUTFIT RUNDOWN CARDS

Each outfit is presented in a bordered card. Multiple cards stack vertically.

### Outfit Card Template
```
class="dim" for borders, class="white bold" for item name, class="gold" for price, class="cyan" for brand

  ┌────────────────────────────────────────────────────────────────────────────┐
  │                                                                            │
  │    ┌──────┐                                                                │
  │    │ .--. │   OVERSIZED BLAZER                                             │
  │    │ |  | │   Brand: The Row                                               │
  │    │ |  | │   Price: $3,200                                                │
  │    │ |  | │   "Slouchy, deconstructed shoulders with                       │
  │    │ `--' │    a raw-hem finish. Seen on every                             │
  │    │  /\  │    second editor at Thom Browne."                              │
  │    └──────┘                                                                │
  │                                                                            │
  │    [shop] [save for later]                                                 │
  │                                                                            │
  └────────────────────────────────────────────────────────────────────────────┘
```

Color notes: "OVERSIZED BLAZER" in `white bold`, "The Row" in `cyan`, "$3,200" in `gold`, quote text in base, "[shop]" links in `green`.

### ASCII Art Mini-Icons for Clothing Items

#### Blazer/Jacket
```
     .----.
    / .--. \
   | | __ | |
   | ||  || |
   | ||  || |
   | ||__|| |
    \`----'/
     `----'
```

#### High Heel Shoe
```
         __
        /  `.
    ___/    |
   |________|
        \  |
         |_|
```

#### Handbag
```
      .----.
     /|    |\
    | |    | |
    | |    | |
    | `----' |
    |________|
```

#### Sunglasses
```
    .-~~~-.  .-~~~-.
   (  (@)  ~~  (@)  )
    `-----'  `-----'
```

#### Dress
```
      .-.
     ( o )
      `-'
     --|--
    /  |  \
   / . | . \
  /  . | .  \
 /_._._|_._._\
      | |
      | |
     _| |_
    |_____|
```

#### Walking Stick / Cane (for the Versace reference)
```
class="magenta"
       ___
      /   )
     /   /
    |   |
    |   |
    |   |
    |   |
    |   |
    |   |
   _|   |_
  |_______|
   $27,000
```

---

## 8. SHOPPING GOSSIP SECTION

### Section Header
```
class="green bold"
  ├──────────────────────── SHOPPING GOSSIP ────────────────────────┤
```

### Gossip Bullet Style
Each bullet uses a small decorative marker:

```
class="pink"       class="white"
    *               Bullet text goes here describing some fashion
                    gossip or shopping intel, wrapping to the next
                    line with a hanging indent.

    *               Another item of gossip. Prices in gold, brand
                    names in cyan, etc.

    *               Third gossip item with a link in green.
```

Alternate bullet markers (use `pink`):
- `*` star
- `~` tilde
- `>>` chevron

---

## 9. PRINCE'S VERSACE WALKING STICK - SPECIAL CALLOUT BOX

A featured highlight box for the Versace walking stick story.

```
class="magenta" for border, class="gold" for price, class="white" for text

  +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
  |                                                                         |
  |         ___                                                             |
  |        /   )     PRINCE'S VERSACE WALKING STICK                         |
  |       /   /                                                             |
  |      |   |      Medusa-head gold walking cane, custom Versace,          |
  |      |   |      circa 1995. Last seen: Paisley Park estate sale.        |
  |      |   |                                                              |
  |      |   |              Estimated value: $27,000                        |
  |      |   |                                                              |
  |     _|   |_     "Fashion is not something that exists in dresses        |
  |    |_______|     only. Fashion is in the sky, in the street..."         |
  |                                                                         |
  +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

---

## 10. NEWSLETTER SHOES - DECORATIVE ELEMENT

A row of shoes as a visual break.

```
class="green"
       __          __          __          __          __
      /  `.       /  `.       /  `.       /  `.       /  `.
  ___/    |   ___/    |   ___/    |   ___/    |   ___/    |
 |________|  |________|  |________|  |________|  |________|
      \  |        \  |        \  |        \  |        \  |
       |_|         |_|         |_|         |_|         |_|
```

---

## 11. CIRCUIT BOARD DECORATIVE ELEMENT

For the "personal circuit boards" reference.

```
class="cyan"
    ┌───┐   ┌───┐   ┌───┐
    │ * ├───┤ * ├───┤ * │
    └─┬─┘   └─┬─┘   └─┬─┘
      │       │       │
    ──┴───────┴───────┴──
      │       │       │
    ┌─┴─┐   ┌─┴─┐   ┌─┴─┐
    │ * ├───┤ * ├───┤ * │
    └───┘   └───┘   └───┘
```

---

## 12. FOOTER

### Pre-Footer Divider
```
class="dim"
  ════════════════════════════════════════════════════════════════════════════════════════
```

### Footer Content
```
class="dim"
                          (c) 2026 Magasin. All rights reserved.
                     Unsubscribe | Preferences | View in browser

class="green"
                              Made with <3 in ASCII
class="dim"
                        ~~~ thanks for reading, see you soon ~~~
```

### Closing Hanger
```
class="dim"
                                     _____
                                    /     \
                                   /       \
                                  |         |
                                   \       /
                                    \_____/
                                       |
                                       |
```

---

## 13. FULL PAGE LAYOUT ORDER

The HTML page should render these sections in this order, top to bottom:

1. **Top border** (full-width `═══...`)
2. **Magasin logo** (centered, large ASCII art)
3. **Tagline** (centered, with dashes above and below)
4. **Hanger decoration** (decorative garment hangers)
5. **Issue title box** (`╔══...╗` double-border box with issue number and title)
6. **Subtitle teaser** (one-liner with `*` separators)
7. **Author/date bar** (single-border box)
8. **Scissors divider** (`->8-`)
9. **Weather widget** (boxed, with cloud art)
10. **Runway divider** (wavy lines with stars)
11. **Fashion figure** (centered silhouette)
12. **Fashion week itinerary** (timeline with vertical bars)
13. **Scissors divider**
14. **Outfit rundown section header**
15. **Outfit cards** (3-5 cards stacked, each with mini clothing icon)
16. **Shoe parade** (row of heel icons)
17. **Prince's Versace callout box** (special bordered feature)
18. **Circuit board decoration**
19. **Shopping gossip section header**
20. **Gossip bullets** (3-5 items)
21. **Pre-footer divider** (`═══...`)
22. **Footer** (copyright, links, closing hanger)

---

## 14. CSS STRUCTURE NOTES

```css
body {
  background: #0a0a0a;
  color: #c0c0c0;
  font-family: 'Courier New', 'Cascadia Mono', 'JetBrains Mono', monospace;
  font-size: 14px;
  line-height: 1.4;
  padding: 20px;
  max-width: 90ch;
  margin: 0 auto;
}

pre {
  margin: 0;
  white-space: pre;
  font-family: inherit;
  font-size: inherit;
  line-height: inherit;
}

/* All ASCII content goes inside <pre> tags */
/* Use <span class="green"> etc. for inline coloring */
/* Each section is a <pre> or <div> containing <pre> blocks */

/* Smooth scroll, no horizontal overflow */
overflow-x: hidden;
overflow-y: auto;

/* Optional scanline effect for CRT feel */
.scanlines::after {
  content: '';
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0,0,0,0.1) 2px,
    rgba(0,0,0,0.1) 4px
  );
  pointer-events: none;
  z-index: 9999;
}

/* Glow effect on green text */
.green {
  text-shadow: 0 0 5px rgba(37, 189, 101, 0.3);
}

/* Blink animation for cursor or accents */
@keyframes blink {
  50% { opacity: 0; }
}

.cursor::after {
  content: '|';
  animation: blink 1s step-start infinite;
  color: #25BD65;
}
```

---

## 15. ADDITIONAL DECORATIVE ELEMENTS

### Sparkle / Star Cluster (use between sections)
```
class="gold"
                               .  *  .
                            *  .  *  .  *
                               .  *  .
```

### Dotted Garment Tag
```
class="dim"
    .............
    :           :
    :   SIZE M  :
    :   $1,200  :
    :...........:
        | |
```

### Needle and Thread (inline decoration)
```
class="dim"
  ---o~~~~~~~~~~~~~~~~~~~~o---
```

### Tiny Crown (for luxury items)
```
class="gold"
     _._
    |   |
   _|...|_
  (_______)
```

---

## END OF DESIGN DOCUMENT

All ASCII blocks above are ready to be embedded in `<pre><span>` structures.
The coder should preserve exact spacing and use the CSS classes as annotated.

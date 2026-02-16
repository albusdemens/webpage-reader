#!/usr/bin/env python3
"""
Reads original.txt (w3m dump of the saved Magasin page) and generates
an ASCII-art styled index.html with VERBATIM text from the original.
"""

import textwrap
import html

INPUT = "/home/albus/Documents/Sandbox/ascii-site/original.txt"
OUTPUT = "/home/albus/Documents/Sandbox/ascii-site/index.html"
WIDTH = 82  # content width for wrapping inside boxes


def read_original():
    with open(INPUT, "r") as f:
        return f.read()


def wrap(text, w=WIDTH, indent="    "):
    """Word-wrap text to width, with indent prefix on continuation lines."""
    lines = []
    for para in text.split("\n"):
        if para.strip() == "":
            lines.append("")
        else:
            wrapped = textwrap.fill(para.strip(), width=w,
                                    initial_indent=indent,
                                    subsequent_indent=indent)
            lines.append(wrapped)
    return "\n".join(lines)


def esc(text):
    """HTML-escape text."""
    return html.escape(text, quote=False)


def parse_sections(raw):
    """Parse the w3m dump into structured sections."""
    lines = raw.split("\n")

    # Find key markers
    sections = {}

    # Title & subtitle
    for i, line in enumerate(lines):
        if line.startswith("452:"):
            sections["title"] = line.strip()
            # Subtitle is next non-empty lines until "laura reilly"
            sub_lines = []
            j = i + 1
            while j < len(lines) and not lines[j].startswith("laura reilly"):
                if lines[j].strip():
                    sub_lines.append(lines[j].strip())
                j += 1
            sections["subtitle"] = " ".join(sub_lines)
            break

    # Author and date
    for i, line in enumerate(lines):
        if line.startswith("laura reilly"):
            sections["author"] = "laura reilly"
            if i + 1 < len(lines):
                sections["date"] = lines[i + 1].strip()
            break

    # Intro paragraph
    for i, line in enumerate(lines):
        if "pop-up Fashion Week" in line:
            intro_lines = []
            j = i
            while j < len(lines) and lines[j].strip() and not lines[j].startswith("━"):
                intro_lines.append(lines[j].strip())
                j += 1
            sections["intro"] = " ".join(intro_lines)
            break

    # Weather
    for i, line in enumerate(lines):
        if line.startswith("Weather report"):
            weather_lines = []
            j = i + 1
            while j < len(lines) and lines[j].strip() and "Upgrade" not in lines[j]:
                if lines[j].strip():
                    weather_lines.append(lines[j].strip())
                j += 1
            sections["weather"] = " ".join(weather_lines)
            break

    # Itinerary - Feb 13
    feb13_entries = []
    feb14_entries = []
    in_feb13 = False
    in_feb14 = False
    current_entry = []

    for i, line in enumerate(lines):
        stripped = line.strip()

        if stripped == "Feb 13":
            in_feb13 = True
            in_feb14 = False
            continue
        if stripped == "Feb 14":
            if current_entry:
                feb13_entries.append(" ".join(current_entry))
                current_entry = []
            in_feb13 = False
            in_feb14 = True
            continue
        if stripped == "some skips":
            if current_entry:
                feb14_entries.append(" ".join(current_entry))
                current_entry = []
            in_feb14 = False
            continue

        if in_feb13 or in_feb14:
            # Skip image refs and section captions
            if stripped.startswith("[") and stripped.endswith("]"):
                continue
            if stripped in ("Calvin, Lippes, Fforme, Kallmeyer",
                          "Eckhaus, Khaite, Bemelmans"):
                continue
            if stripped == "":
                if current_entry:
                    target = feb13_entries if in_feb13 else feb14_entries
                    target.append(" ".join(current_entry))
                    current_entry = []
                continue
            current_entry.append(stripped)

    sections["feb13"] = feb13_entries
    sections["feb14"] = feb14_entries

    # Outfits
    outfits = {}
    # AM
    for i, line in enumerate(lines):
        if line.strip() == "AM" and i > 100:
            outfit_lines = []
            j = i + 1
            while j < len(lines):
                s = lines[j].strip()
                if s == "PM":
                    break
                if s and not (s.startswith("[") and s.endswith("]")):
                    outfit_lines.append(s)
                j += 1
            outfits["am"] = " ".join(outfit_lines)
            break

    # PM
    for i, line in enumerate(lines):
        if line.strip() == "PM" and i > 100:
            outfit_lines = []
            j = i + 1
            while j < len(lines):
                s = lines[j].strip()
                if s == "PM (next day)":
                    break
                if s and not (s.startswith("[") and s.endswith("]")):
                    outfit_lines.append(s)
                j += 1
            outfits["pm"] = " ".join(outfit_lines)
            break

    # PM (next day)
    for i, line in enumerate(lines):
        if line.strip() == "PM (next day)":
            outfit_lines = []
            j = i + 1
            while j < len(lines):
                s = lines[j].strip()
                if s == "Shopping gossip":
                    break
                if s and not (s.startswith("[") and s.endswith("]")):
                    outfit_lines.append(s)
                j += 1
            outfits["pm2"] = " ".join(outfit_lines)
            break

    sections["outfits"] = outfits

    # Shopping gossip bullets - extract verbatim
    gossip_bullets = []
    in_gossip = False
    current_bullet = []

    for i, line in enumerate(lines):
        if line.strip() == "Shopping gossip":
            in_gossip = True
            continue
        if in_gossip and line.strip().startswith("━"):
            if current_bullet:
                gossip_bullets.append(" ".join(current_bullet))
            break
        if in_gossip:
            stripped = line.strip()
            # Skip image refs and caption
            if stripped.startswith("[") and stripped.endswith("]"):
                continue
            if stripped in ("Khaite, Zoe Latta, Khaite, Prince", ""):
                if current_bullet:
                    gossip_bullets.append(" ".join(current_bullet))
                    current_bullet = []
                continue
            if stripped.startswith("•"):
                if current_bullet:
                    gossip_bullets.append(" ".join(current_bullet))
                    current_bullet = []
                current_bullet.append(stripped[1:].strip())
            elif current_bullet:
                current_bullet.append(stripped)

    if current_bullet:
        gossip_bullets.append(" ".join(current_bullet))

    sections["gossip"] = gossip_bullets

    # Footer
    sections["footer_affiliate"] = ""
    sections["footer_instagram"] = ""
    for i, line in enumerate(lines):
        if "Magasin may earn" in line:
            fl = []
            j = i
            while j < len(lines) and lines[j].strip() and not lines[j].startswith("Follow"):
                fl.append(lines[j].strip())
                j += 1
            sections["footer_affiliate"] = " ".join(fl)
        if "Instagram" in line and "magasin" in line:
            sections["footer_instagram"] = line.strip()

    return sections


def itinerary_entry(entry_text, w=76):
    """Format a single itinerary entry with wrapping."""
    # Split time from description
    parts = entry_text.split(" — ", 1) if " — " in entry_text else entry_text.split(" —", 1) if " —" in entry_text else [entry_text]

    time_and_name = parts[0].strip()
    description = parts[1].strip() if len(parts) > 1 else ""

    lines = []
    lines.append(f'<span class="dim">         ├──</span>  <span class="green">{esc(time_and_name)}</span>')

    if description:
        wrapped = textwrap.wrap(description, width=w - 17)
        for wl in wrapped:
            lines.append(f'<span class="dim">         │</span>    {esc(wl)}')

    lines.append('<span class="dim">         │</span>')
    return "\n".join(lines)


def outfit_card(title, text, icon_art, w=74):
    """Build an outfit card with border."""
    border_top = "  ┌" + "─" * 76 + "┐"
    border_bot = "  └" + "─" * 76 + "┘"
    empty = "  │" + " " * 76 + "│"

    # Split items by /
    items = [item.strip() for item in text.split("/")]

    lines = []
    lines.append(f'<span class="dim">{border_top}</span>')
    lines.append(f'<span class="dim">{empty}</span>')

    # Icon + title
    icon_lines = icon_art.split("\n")
    lines.append(f'<span class="dim">  │</span>    <span class="dim">┌──────┐</span>                                                                <span class="dim">│</span>')

    # First icon line + title
    il = icon_lines[0] if len(icon_lines) > 0 else "      "
    lines.append(f'<span class="dim">  │</span>    <span class="dim">│</span> <span class="green">{il}</span> <span class="dim">│</span>   <span class="white bold">{esc(title)}</span>' + " " * max(0, 57 - len(title)) + '<span class="dim">│</span>')

    # Remaining icon lines + items
    for idx in range(1, max(len(icon_lines), len(items) + 1)):
        il = icon_lines[idx] if idx < len(icon_lines) else "    "

        if idx - 1 < len(items):
            item_text = esc(items[idx - 1])
            # Truncate if too long
            if len(items[idx - 1]) > 58:
                item_wrapped = textwrap.wrap(items[idx - 1], width=56)
                item_text = esc(item_wrapped[0])
                # We'll add continuation lines later
        else:
            item_text = ""

        padding = " " * max(0, 59 - len(items[idx - 1]) if idx - 1 < len(items) else 63)

        if idx == len(icon_lines) - 1:
            lines.append(f'<span class="dim">  │</span>    <span class="dim">└──────┘</span>   {item_text}' + " " * max(0, 63 - len(item_text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))) + '<span class="dim">│</span>')
        elif idx < len(icon_lines):
            lines.append(f'<span class="dim">  │</span>    <span class="dim">│</span> <span class="green">{il}</span> <span class="dim">│</span>   {item_text}' + " " * max(0, 59 - len(item_text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))) + '<span class="dim">│</span>')
        else:
            lines.append(f'<span class="dim">  │</span>               {item_text}' + " " * max(0, 63 - len(item_text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))) + '<span class="dim">│</span>')

    lines.append(f'<span class="dim">{empty}</span>')
    lines.append(f'<span class="dim">{border_bot}</span>')
    return "\n".join(lines)


def gossip_bullet(text, w=72):
    """Format a gossip bullet with wrapping."""
    wrapped = textwrap.wrap(text, width=w)
    lines = []
    lines.append(f'    <span class="pink">*</span>   {esc(wrapped[0])}')
    for wl in wrapped[1:]:
        lines.append(f'        {esc(wl)}')
    lines.append("")
    return "\n".join(lines)


def build_html(sections):
    """Build the full ASCII HTML page."""

    # Build itinerary sections
    feb13_html = ""
    for entry in sections["feb13"]:
        feb13_html += itinerary_entry(entry) + "\n"

    feb14_html = ""
    for entry in sections["feb14"]:
        feb14_html += itinerary_entry(entry) + "\n"

    # Build gossip
    gossip_html = ""
    for bullet in sections["gossip"]:
        gossip_html += gossip_bullet(bullet) + "\n"

    # Build outfit items as wrapped text blocks
    def outfit_block(label, text, w=72):
        items = [item.strip() for item in text.split("/")]
        lines = []
        for item in items:
            wrapped = textwrap.wrap(item, width=w)
            for wl in wrapped:
                lines.append(f'        {esc(wl)}')
        return "\n".join(lines)

    am_items = outfit_block("AM", sections["outfits"].get("am", ""))
    pm_items = outfit_block("PM", sections["outfits"].get("pm", ""))
    pm2_items = outfit_block("PM (next day)", sections["outfits"].get("pm2", ""))

    # Wrap intro
    intro_wrapped = textwrap.fill(sections.get("intro", ""), width=72,
                                   initial_indent="  ", subsequent_indent="  ")

    # Wrap weather
    weather_wrapped = textwrap.fill(sections.get("weather", ""), width=72,
                                     initial_indent="  ", subsequent_indent="  ")

    # Wrap footer
    footer_aff = textwrap.fill(sections.get("footer_affiliate", ""), width=72,
                                initial_indent="  ", subsequent_indent="  ")

    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Magasin - #452: NYFW Days 4 + 5</title>
<style>
  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    background: #0a0a0a;
    color: #c0c0c0;
    font-family: 'Courier New', 'Fira Code', 'Cascadia Mono', monospace;
    font-size: 14px;
    line-height: 1.4;
    padding: 20px;
    max-width: 90ch;
    margin: 0 auto;
    overflow-x: hidden;
    -webkit-font-smoothing: antialiased;
  }}

  pre {{ margin: 0; white-space: pre; font-family: inherit; font-size: inherit; line-height: inherit; }}
  section {{ margin: 8px 0; }}

  .green       {{ color: #25BD65; text-shadow: 0 0 5px rgba(37, 189, 101, 0.3); }}
  .bright-green{{ color: #3DFF8A; text-shadow: 0 0 8px rgba(61, 255, 138, 0.4); }}
  .dim         {{ color: #555555; }}
  .white       {{ color: #f0f0f0; }}
  .gold        {{ color: #D4A843; text-shadow: 0 0 4px rgba(212, 168, 67, 0.2); }}
  .pink        {{ color: #E8789A; }}
  .cyan        {{ color: #5BC4BF; }}
  .red         {{ color: #C44040; }}
  .magenta     {{ color: #B266CC; text-shadow: 0 0 5px rgba(178, 102, 204, 0.3); }}
  .bold        {{ font-weight: bold; }}

  @keyframes blink {{
    0%, 49% {{ opacity: 1; }}
    50%, 100% {{ opacity: 0; }}
  }}
  @keyframes glowPulse {{
    0%, 100% {{ text-shadow: 0 0 5px rgba(37, 189, 101, 0.3); }}
    50%      {{ text-shadow: 0 0 12px rgba(37, 189, 101, 0.6), 0 0 20px rgba(37, 189, 101, 0.2); }}
  }}
  @keyframes fadeInUp {{
    from {{ opacity: 0; transform: translateY(12px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
  }}

  .cursor::after {{ content: '\\2588'; animation: blink 1s step-start infinite; color: #25BD65; }}
  .glow-pulse {{ animation: glowPulse 3s ease-in-out infinite; }}
  .fade-in {{ animation: fadeInUp 0.6s ease-out both; }}
  .fade-in-1  {{ animation-delay: 0.1s; }}
  .fade-in-2  {{ animation-delay: 0.2s; }}
  .fade-in-3  {{ animation-delay: 0.3s; }}
  .fade-in-4  {{ animation-delay: 0.4s; }}
  .fade-in-5  {{ animation-delay: 0.5s; }}
  .fade-in-6  {{ animation-delay: 0.6s; }}

  body::after {{
    content: '';
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.08) 2px, rgba(0,0,0,0.08) 4px);
    pointer-events: none;
    z-index: 9999;
  }}

  ::selection {{ background: #25BD65; color: #0a0a0a; }}
  ::-webkit-scrollbar {{ width: 8px; }}
  ::-webkit-scrollbar-track {{ background: #0a0a0a; }}
  ::-webkit-scrollbar-thumb {{ background: #333; border-radius: 4px; }}
  ::-webkit-scrollbar-thumb:hover {{ background: #25BD65; }}
</style>
</head>
<body>

<section class="fade-in fade-in-1">
<pre>
<span class="dim">══════════════════════════════════════════════════════════════════════════════════════</span>
</pre>
</section>

<section class="fade-in fade-in-1">
<pre>
<span class="green bold glow-pulse">    ___  ___                        _
    |  \\/  |                       (_)
    | .  . | __ _  __ _  __ _ ___  _ _ __
    | |\\/| |/ _` |/ _` |/ _` / __|| | '_ \\
    | |  | | (_| | (_| | (_| \\__ \\| | | | |
    \\_|  |_/\\__,_|\\__, |\\__,_|___/|_|_| |_|
                   __/ |
                  |___/</span>
</pre>
</section>

<section class="fade-in fade-in-2">
<pre>
<span class="dim">             - - - - - - - - - - - - - - - - - - -</span>
<span class="white">              It's a store. It's a magazine.</span>
<span class="green">            (It's a fashion shopping newsletter.)</span>
<span class="dim">             - - - - - - - - - - - - - - - - - - -</span>
</pre>
</section>

<section class="fade-in fade-in-2">
<pre>
<span class="dim">         _.-._.-._.-._.-._.-._.-._.-._.-._.-._.-._.-._.-.
        |                                               |
        `---. .---. .---. .---. .---. .---. .---. .---'
             |     |     |     |     |     |     |
             V     V     V     V     V     V     V</span>
</pre>
</section>

<section class="fade-in fade-in-3">
<pre>
<span class="dim">  ╔════════════════════════════════════════════════════════════════════════════╗
  ║</span>                                                                            <span class="dim">║</span>
  <span class="dim">║</span>                    <span class="gold bold"># 4 5 2</span>                                                 <span class="dim">║</span>
  <span class="dim">║</span>    <span class="white bold">{esc(sections["title"])}</span>    <span class="dim">║</span>
  <span class="dim">║</span>                                                                            <span class="dim">║</span>
<span class="dim">  ╚════════════════════════════════════════════════════════════════════════════╝</span>
</pre>
</section>

<section class="fade-in fade-in-3">
<pre>
<span class="cyan">  {esc(sections["subtitle"])}</span>
</pre>
</section>

<section class="fade-in fade-in-4">
<pre>
<span class="dim">  ┌────────────────────────────────────────────────────────────────────────────┐
  │</span>  <span class="white">{esc(sections["author"])}</span>                                          <span class="dim">{esc(sections["date"])}         │
  └────────────────────────────────────────────────────────────────────────────┘</span>
</pre>
</section>

<section class="fade-in fade-in-4">
<pre>
<span class="dim">  - - - - - - - - - - - -</span><span class="green">&gt;8</span><span class="dim">- - - - - - - - - - - - - - - - - - - - - - - - - -</span>
</pre>
</section>

<section class="fade-in fade-in-4">
<pre>
{esc(intro_wrapped)}
</pre>
</section>

<section class="fade-in fade-in-4">
<pre>
<span class="green bold">  Weather report</span>
</pre>
<pre>
<span class="dim">         ┌─────────────────────────┐
         │</span>   <span class="white bold">NEW YORK CITY</span>         <span class="dim">│
         │</span>      <span class="dim">.-~~~-.</span>            <span class="dim">│
         │</span>    <span class="dim">.~       ~.</span>          <span class="dim">│
         │</span>   <span class="dim">(  CLOUDY   )</span>         <span class="dim">│
         │</span>    <span class="dim">`~.     .~'</span>          <span class="dim">│
         │</span>       <span class="dim">`-~-'</span>             <span class="dim">│
         │</span>      <span class="red bold">39</span><span class="dim">ºF / 4º C</span>         <span class="dim">│
         └─────────────────────────┘</span>
</pre>
<pre>
{esc(weather_wrapped)}
</pre>
</section>

<section class="fade-in fade-in-5">
<pre>
<span class="dim">  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                              </span><span class="gold">* * * * *</span><span class="dim">
  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~</span>
</pre>
</section>

<section class="fade-in fade-in-5">
<pre>
<span class="green">                                   ,;,
                                  (o o)
                               ooO--(_)--Ooo
                                  \\   /
                                   | |
                                 .'   `.
                               .'  / \\  `.
                             .'   /   \\   `.
                           .'    /     \\    `.
                          '----./       \\.----'
                               |         |
                               |         |
                               |         |
                              /           \\
                             /             \\
                            '               `</span>
</pre>
<pre>
<span class="dim">                     Calvin, Lippes, Fforme, Kallmeyer</span>
</pre>
</section>

<section class="fade-in fade-in-5">
<pre>
<span class="green bold">  ├──────────────────────── FASHION WEEK ITINERARY ────────────────────────┤</span>
</pre>
</section>

<section class="fade-in fade-in-5">
<pre>
<span class="dim">  ┌─────────────┐</span>
  <span class="dim">│</span>  <span class="gold bold">FEB 13 THU</span> <span class="dim">│</span>
  <span class="dim">└──────┬──────┘</span>
         <span class="dim">│</span>
{feb13_html}</pre>
</section>

<section>
<pre>
<span class="dim">                     Eckhaus, Khaite, Bemelmans</span>
</pre>
</section>

<section class="fade-in fade-in-5">
<pre>
<span class="dim">  ┌─────────────┐</span>
  <span class="dim">│</span>  <span class="gold bold">FEB 14 FRI</span> <span class="dim">│</span>
  <span class="dim">└──────┬──────┘</span>
         <span class="dim">│</span>
{feb14_html}         <span class="dim">V</span>
</pre>
</section>

<section>
<pre>
<span class="dim">  some skips</span>
</pre>
</section>

<section class="fade-in fade-in-5">
<pre>
<span class="dim">  - - - - - - - - - - - -</span><span class="green">&gt;8</span><span class="dim">- - - - - - - - - - - - - - - - - - - - - - - - - -</span>
</pre>
</section>

<section class="fade-in fade-in-6">
<pre>
<span class="green bold">  ├────────────────────────── OUTFIT RUNDOWN ──────────────────────────┤</span>
</pre>
</section>

<section class="fade-in fade-in-6">
<pre>
<span class="dim">  ┌────────────────────────────────────────────────────────────────────────────┐
  │</span>                                                                            <span class="dim">│</span>
  <span class="dim">│</span>    <span class="white bold">AM</span>                                                                      <span class="dim">│</span>
  <span class="dim">│</span>                                                                            <span class="dim">│</span>
{am_items}
  <span class="dim">│</span>                                                                            <span class="dim">│</span>
<span class="dim">  └────────────────────────────────────────────────────────────────────────────┘</span>
</pre>
</section>

<section>
<pre>
<span class="dim">  ---o~~~~~~~~~~~~~~~~~~~~o---</span>
</pre>
</section>

<section class="fade-in fade-in-6">
<pre>
<span class="dim">  ┌────────────────────────────────────────────────────────────────────────────┐
  │</span>                                                                            <span class="dim">│</span>
  <span class="dim">│</span>    <span class="white bold">PM</span>                                                                      <span class="dim">│</span>
  <span class="dim">│</span>                                                                            <span class="dim">│</span>
{pm_items}
  <span class="dim">│</span>                                                                            <span class="dim">│</span>
<span class="dim">  └────────────────────────────────────────────────────────────────────────────┘</span>
</pre>
</section>

<section>
<pre>
<span class="dim">  ---o~~~~~~~~~~~~~~~~~~~~o---</span>
</pre>
</section>

<section class="fade-in fade-in-6">
<pre>
<span class="dim">  ┌────────────────────────────────────────────────────────────────────────────┐
  │</span>                                                                            <span class="dim">│</span>
  <span class="dim">│</span>    <span class="white bold">PM (next day)</span>                                                             <span class="dim">│</span>
  <span class="dim">│</span>                                                                            <span class="dim">│</span>
{pm2_items}
  <span class="dim">│</span>                                                                            <span class="dim">│</span>
<span class="dim">  └────────────────────────────────────────────────────────────────────────────┘</span>
</pre>
</section>

<section>
<pre>
<span class="dim">  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .</span>
</pre>
<pre>
<span class="green">       __          __          __          __          __
      /  `.       /  `.       /  `.       /  `.       /  `.
  ___/    |   ___/    |   ___/    |   ___/    |   ___/    |
 |________|  |________|  |________|  |________|  |________|
      \\  |        \\  |        \\  |        \\  |        \\  |
       |_|         |_|         |_|         |_|         |_|</span>
</pre>
<pre>
<span class="dim">  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .</span>
</pre>
</section>

<section class="fade-in fade-in-6">
<pre>
<span class="green bold">  ├───────────────────────── SHOPPING GOSSIP ─────────────────────────┤</span>
</pre>
<pre>
<span class="dim">                     Khaite, Zoe Latta, Khaite, Prince</span>
</pre>
</section>

<section class="fade-in fade-in-6">
<pre>

{gossip_html}
</pre>
</section>

<section>
<pre>
<span class="dim">══════════════════════════════════════════════════════════════════════════════════════</span>
</pre>
</section>

<section>
<pre>
{esc(footer_aff)}

  <span class="green">{esc(sections.get("footer_instagram", ""))}</span>

<span class="dim">                          (c) 2026 laura reilly
                     Privacy · Terms · Collection notice</span>

<span class="green">                              Made with &lt;3 in ASCII</span>
<span class="dim">                        ~~~ thanks for reading, see you soon ~~~</span>
</pre>
</section>

<section>
<pre>
  <span class="cursor"></span>
</pre>
</section>

</body>
</html>'''

    return page


def main():
    raw = read_original()
    sections = parse_sections(raw)

    print(f"Parsed sections:")
    print(f"  Title: {sections.get('title', 'MISSING')[:60]}...")
    print(f"  Subtitle: {sections.get('subtitle', 'MISSING')[:60]}...")
    print(f"  Author: {sections.get('author', 'MISSING')}")
    print(f"  Date: {sections.get('date', 'MISSING')}")
    print(f"  Intro: {sections.get('intro', 'MISSING')[:60]}...")
    print(f"  Weather: {sections.get('weather', 'MISSING')[:60]}...")
    print(f"  Feb 13 entries: {len(sections.get('feb13', []))}")
    print(f"  Feb 14 entries: {len(sections.get('feb14', []))}")
    print(f"  Outfits: {list(sections.get('outfits', {}).keys())}")
    print(f"  Gossip bullets: {len(sections.get('gossip', []))}")

    html_content = build_html(sections)

    with open(OUTPUT, "w") as f:
        f.write(html_content)

    print(f"\nWrote {len(html_content)} bytes to {OUTPUT}")


if __name__ == "__main__":
    main()

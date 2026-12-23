#!/usr/bin/env python3
"""Rebuild knowledge/ from Google's live Search documentation. Python 3.9+, no dependencies.

    python3 refresh.py

1. Finds pages from Google's sitemaps plus links inside the docs.
2. Downloads Google's own Markdown version of each page.
3. Drops pages whose live URL now redirects (retired or moved docs).
4. Compares with the last run. Anything Google changed or removed is saved in history/ first.
5. Writes one indexed file per page into knowledge/.

Nothing in history/ is ever deleted or overwritten.
"""
import datetime, difflib, gzip, html, re, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

B = "https://developers.google.com"
OUT = Path(__file__).resolve().parent / "knowledge"
SCOPE = re.compile(r"^/(search/(docs|help|apis|updates)|crawling/docs)(/|$)")
HIST = OUT.parent / "history"
TODAY = datetime.date.today().isoformat()
SECTIONS = [
    ("fundamentals", "Fundamentals and AI guidance"), ("essentials", "Search Essentials and spam policies"),
    ("ranking", "Ranking and updates"), ("crawling-indexing", "Crawling and indexing"),
    ("crawlers", "Google crawlers, robots.txt and crawl budget"), ("appearance", "Search appearance"),
    ("structured-data", "Structured data"), ("monitor-debug", "Monitoring and debugging"),
    ("specialty", "Ecommerce, international and explicit content"), ("api", "Indexing API and Trends API"),
    ("help", "Help and FAQs"), ("changelog", "Documentation changelog"),
    ("office-hours", "Office hours transcripts (historical)"), ("overview", "Overview")]


def fetch(url):
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 docs-archive", "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=90) as r:
                b = r.read()
                if b[:2] == b"\x1f\x8b":
                    b = gzip.decompress(b)
                return r.status, r.geturl(), b.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503):
                return e.code, url, ""
        except OSError:
            pass
        time.sleep(3 * (i + 1))
    return 0, url, ""


def norm(u):
    u = re.sub(r"\.md(\.txt)?$", "", u.replace(B, "").split("#")[0].split("?")[0]).rstrip("/")
    return u if SCOPE.match(u) and not u.endswith(".rss") else None


def discover():
    maps = re.findall(r"<loc>([^<]+)", fetch(B + "/sitemap.xml")[2])
    # The last three are superseded pages whose old Markdown is still online but no longer linked from the docs.
    found = {"/search/docs", "/search/updates", "/search/docs/appearance/core-updates",
             "/search/docs/appearance/ranking-systems-guide", "/search/docs/crawling-indexing/amp/about-amp"}
    def one(m):
        return {norm(u) for u in re.findall(r"<loc>(" + re.escape(B) + r"/(?:search|crawling)/[^<]+)</loc>", fetch(m)[2]) if "hl=" not in u}
    with ThreadPoolExecutor(4) as ex:
        for s in ex.map(one, maps):
            found |= s
    return found - {None}


def pull(seed):
    pages, missing, seen, todo = {}, {}, set(), set(seed)
    while todo:
        seen |= todo
        new = set()
        with ThreadPoolExecutor(5) as ex:
            for p, (st, _, t) in zip(sorted(todo), ex.map(lambda p: fetch(B + p + ".md.txt"), sorted(todo))):
                if st != 200 or t.lstrip()[:9].lower() == "<!doctype":
                    missing[p] = st
                    continue
                pages[p] = t
                new |= {norm(u) for u in re.findall(r"https://developers\.google\.com/[^\s)\]\"'>`]+", t)}
        todo = new - {None} - seen
    return pages, missing


def meta(p):
    st, final, h = fetch(B + p + "?hl=en")
    g = lambda rx: (html.unescape(m[1]).strip() if (m := re.search(rx, h)) else "")
    return dict(status=st, final=final.replace(B, "").split("?")[0].split("#")[0].rstrip("/"),
                updated=g(r"Last updated (\d{4}-\d\d-\d\d)"), desc=g(r'<meta name="description" content="([^"]*)'),
                title=g(r'<meta property="og:title" content="([^"]*)'))


squash = lambda s: re.sub(r"[\s\\]+", "", s)


def clean(t):
    """Drop the escaped one-line copy Google emits before each code block; tidy links."""
    L, out, i = t.split("\n"), [], 0
    while i < len(L):
        m = re.match(r"\s*(`{3,}|~{3,})", L[i])
        if m:
            j = i + 1
            while j < len(L) and not re.match(r"\s*" + re.escape(m[1]) + r"\s*$", L[j]):
                j += 1
            code, k = squash("".join(L[i + 1:j])), len(out) - 1
            while k >= 0 and not out[k].strip():
                k -= 1
            if k >= 0 and len(code) > 40 and squash(out[k]) == code:
                del out[k:]
                out.append("")
            out += L[i:j + 1]
            i = j + 1
        else:
            out.append(L[i])
            i += 1
    t = "\n".join(out)
    t = re.sub(r"(https://developers\.google\.com/[^\s)#\]]+?)\.md\.txt", r"\1", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"


def name(p):
    if p in ("/search/docs",):
        return "overview", "overview--search-docs-home"
    rules = [("/search/docs/appearance/structured-data", "structured-data"), ("/search/help/office-hours", "office-hours"),
             ("/search/updates", "changelog"), ("/crawling/docs/changelog", "changelog"), ("/crawling/docs", "crawlers"),
             ("/search/help", "help"), ("/search/apis", "api")]
    for pre, sec in rules:
        if p == pre or p.startswith(pre + "/"):
            rest = p[len(pre):].strip("/")
            if p == "/crawling/docs/changelog":
                rest = "crawling-docs"
            return sec, sec + "--" + (rest.replace("/", "--") or "index")
    parts = p.replace("/search/docs/", "").split("/")
    return parts[0], parts[0] + "--" + ("--".join(parts[1:]) or "index")


def title_of(p, t, m):
    h1 = [x for x in re.findall(r"^# (.+)$", t[:600], re.M)]
    s = m["title"] or (h1[0] if h1 else p.rsplit("/", 1)[-1])
    return re.sub(r"\s*\|\s*Google.*$", "", s).replace("`", "").replace('"', "'").strip()


def crumbs(t, title, url, note="From"):
    """Repeat page title and URL under each H2 so a retrieved chunk can still be cited."""
    out, fence = [], None
    for l in t.split("\n"):
        m = re.match(r"\s*(`{3,}|~{3,})", l)
        if m:
            fence = m[1] if fence is None else (None if l.strip().startswith(fence) else fence)
        out.append(l)
        if fence is None and l.startswith("## "):
            out.append(f"\n*{note}: {title} ({url})*")
    return "\n".join(out)


def parse(text):
    """Split one of our files into (metadata, body without our source labels)."""
    _, fm, body = text.split("---\n", 2)
    md = {k: v.strip().strip('"') for k, v in (l.split(": ", 1) for l in fm.strip().split("\n"))}
    body = re.sub(r"\A\s*> \*\*[^\n]*Historical copy\.[^\n]*\n", "", body)
    return md, re.sub(r"(?m)\n^\*(?:From|RETIRED|OLD VERSION)[^\n]*\(https://developers\.google\.com[^\n]*\)\*\n", "", body).strip() + "\n"


def slug(p):
    return re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-")


def archive(kind, p, title, body, updated, captured, now=""):
    """Save an old page. kind is RETIRED (page gone) or OLD (page still live, wording changed or moved)."""
    HIST.mkdir(exist_ok=True)
    n = 1
    while True:
        f = HIST / (f"{kind}--{slug(p.split('/docs/')[-1])}--{captured}" + (f"-{n}" if n > 1 else "") + ".md")
        if not f.exists():
            break
        if parse(f.read_text(encoding="utf-8"))[1] == body.strip() + "\n":
            return f.name
        n += 1
    status = {"RETIRED": "RETIRED, page removed by Google", "OLD": "OLD VERSION, replaced"}.get(kind, "OLD VERSION, from the Wayback Machine")
    note = ("RETIRED" if kind == "RETIRED" else "OLD VERSION") + f" Google guidance, captured {captured}, not current. From"
    f.write_text(f'---\ntitle: "{title}"\nstatus: {status}\nsource: {B}{p}\ncurrent_page: {B + now if now else "none"}\n'
                 f'google_last_updated: {updated or "not shown"}\ncaptured: {captured}\n---\n\n'
                 f"> **{status}.** Historical copy. Do not follow as current guidance.\n\n"
                 + crumbs(body, title, B + p, note), encoding="utf-8")
    return f.name


def history_index():
    if not HIST.exists():
        return
    r = {"RETIRED": [], "OLD": [], "WAYBACK": []}
    for f in sorted(HIST.glob("*--*.md")):
        md = parse(f.read_text(encoding="utf-8"))[0]
        now = md.get("current_page", "none")
        r[f.name.split("--")[0]].append(f"- `{f.name}`: **{md['title']}**, captured {md['captured']}, was {md['source']}"
                                        + (f", now {now}" if now != "none" else ""))
    t = "# Index of historical Google Search docs\n\nCopies of guidance Google has removed, moved or rewritten. None of it is current.\n"
    for k, label in (("RETIRED", "Retired: page removed"), ("OLD", "Old versions: page moved or rewritten"), ("WAYBACK", "Older versions from the Wayback Machine")):
        if r[k]:
            t += f"\n## {label}\n\n" + "\n".join(r[k]) + "\n"
    (HIST / "00-HISTORY-INDEX.md").write_text(t, encoding="utf-8")


def log_changes(old, new, retired):
    """Archive every changed or vanished page, then log exactly which lines went and which arrived."""
    entries = []
    for p, (md, body) in sorted(old.items()):
        key = p.split("#")[0]
        cap = md["retrieved"]
        if p not in new:
            now = retired.get(key, "gone")
            moved = now not in ("gone", "/search/updates")
            f = archive("OLD" if moved else "RETIRED", key, md["title"], body, md["google_last_updated"], cap, now if moved else "")
            entries.append(f"### {'MOVED' if moved else 'REMOVED'}: {md['title']}\n\n{B}{key}" + (f" -> {B}{now}" if moved else "") + f"\n\nFull copy: `{f}`\n")
        elif new[p][1] != body:
            d = [l for l in difflib.unified_diff(body.split("\n"), new[p][1].split("\n"), lineterm="", n=0)][2:]
            gone = [l[1:].strip() for l in d if l[0] == "-" and l[1:].strip()]
            came = [l[1:].strip() for l in d if l[0] == "+" and l[1:].strip()]
            if not gone and not came:
                continue
            f = ""
            if gone:
                f = archive("OLD", p.replace("#", "-"), md["title"], body, md["google_last_updated"], cap, key)
            e = f"### CHANGED: {md['title']}\n\n{B}{key}\n"
            if f:
                e += f"\nFull old copy: `{f}`\n\n**Removed or reworded**\n\n" + "\n".join("- " + x for x in gone) + "\n"
            if came:
                e += "\n**Added**\n\n" + "\n".join("- " + x for x in came) + "\n"
            entries.append(e)
    entries += [f"### NEW: {new[p][0]}\n\n{B}{p}\n" for p in sorted(set(new) - set(old))] if old else []
    if entries:
        HIST.mkdir(exist_ok=True)
        since = max(md["retrieved"] for md, _ in old.values())
        f = HIST / f"CHANGES-{TODAY[:4]}.md"
        prev = f.read_text(encoding="utf-8") if f.exists() else f"# What Google changed in its Search docs, {TODAY[:4]}\n\nCompared run to run, so it includes edits Google never announced.\n"
        f.write_text(prev + f"\n## Found {TODAY} (compared with {since})\n\n" + "\n".join(entries), encoding="utf-8")
    return len(entries)


def main():
    old = {}
    for f in OUT.glob("*--*.md"):
        md, body = parse(f.read_text(encoding="utf-8"))
        p = md["source"].replace(B, "")
        old[p + ("#" + f.stem[-4:] if p == "/search/updates" else "")] = (md, body)
    print("Finding pages...")
    pages, missing = pull(discover() | {p.split("#")[0] for p in old})
    trouble = [p for p, st in missing.items() if st != 404 and st != 200]
    if trouble:
        sys.exit(f"Stopped, nothing written: {len(trouble)} pages failed to download, such as {trouble[0]}. Try again later.")
    print(len(pages), "Markdown pages; checking each against its live URL...")
    with ThreadPoolExecutor(5) as ex:
        M = dict(zip(pages, ex.map(meta, pages)))
    failed = [p for p in pages if M[p]["status"] not in (200, 404, 410)]
    if failed or len(pages) < 150:
        sys.exit(f"Stopped, nothing written: {len(pages)} pages found, {len(failed)} could not be checked. Try again later.")
    live = {p for p in pages if M[p]["status"] == 200 and M[p]["final"] == p}
    retired = {p: M[p]["final"] if M[p]["status"] == 200 else "gone" for p in pages if p not in live}
    lost = {p.split("#")[0] for p in old} - live
    if len(lost) > max(20, len(old) // 4):
        sys.exit(f"Stopped, nothing written: {len(lost)} known pages vanished at once, which looks like a fault. Try again later.")
    rows, files, new = [], {}, {}

    def write(sec, fn, title, p, m, body, desc):
        assert fn not in files, fn
        fm = (f'---\ntitle: "{title}"\nsource: {B}{p}\nsection: {dict(SECTIONS)[sec]}\n'
              f'google_last_updated: {m["updated"] or "not shown"}\nretrieved: {TODAY}\n---\n\n')
        files[fn] = fm + body
        new[p + ("#" + fn[-4:] if p == "/search/updates" else "")] = (title, parse(fm + body)[1])
        rows.append((sec, fn, title, m["updated"], desc))

    for p in sorted(live):
        t, m = clean(pages[p]), M[p]
        sec, fn = name(p)
        title = title_of(p, t, m)
        if p == "/search/updates":
            years = {}
            for part in re.split(r"(?m)^(?=## )", t)[1:]:
                y = re.match(r"## .*?(20\d\d)", part)
                years.setdefault(y[1] if y else "other", []).append(part)
            for y, parts in years.items():
                write(sec, f"changelog--search-docs-{y}", f"Search documentation updates {y}", p, m,
                      f"# Search documentation updates {y}\n\n" + "".join(parts), f"What Google changed in the Search docs in {y}, and why.")
            continue
        write(sec, fn, title, p, m, crumbs(t, title, B + p), m["desc"])

    # Keep the old Markdown Google leaves online after it retires or moves a page.
    current = {parse(x)[1] for x in files.values()}
    n = log_changes(old, new, retired)
    kept = {parse(f.read_text(encoding="utf-8"))[1] for f in HIST.glob("*--*.md")} if HIST.exists() else set()
    for p, now in sorted(retired.items(), key=lambda x: "/advanced/" in x[0]):
        body = clean(pages[p])
        if body in current or body in kept:
            continue
        gone = now in ("/search/updates", "gone")
        kept.add(body)
        archive("RETIRED" if gone else "OLD", p, title_of(p, body, {"title": ""}), body, "", TODAY, "" if gone else now)
    history_index()
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.md"):
        f.unlink()
    for fn, text in files.items():
        (OUT / (fn + ".md")).write_text(text, encoding="utf-8")

    idx = [f"# Index of Google Search documentation\n\nRetrieved {TODAY}. {len(live)} live pages in {len(rows)} files.\n",
           "Start here to find the right file. Dates are Google's own last-updated dates.\n"]
    for sec, label in SECTIONS:
        r = sorted(x for x in rows if x[0] == sec)
        if r:
            idx.append(f"\n## {label}\n")
            idx += [f"- `{fn}.md`: **{ti}**" + (f" ({u})" if u else "") + (f". {d}" if d else "") for _, fn, ti, u, d in r]
    idx.append("\n\nContent: Google Search Central, CC BY 4.0; code samples Apache 2.0. Reformatted: duplicate code lines "
               "removed, link suffixes tidied, source labels added, changelog split by year.")
    (OUT / "00-INDEX.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

    r = [f"# Retired and moved Google Search docs\n\nChecked {TODAY}. These old URLs no longer serve their own page. "
         "Do not recommend a feature listed as retired. Not a full history: see the changelog files for older removals.\n", "## Retired: now redirects to the changelog, or gone\n"]
    r += [f"- {B}{p}" for p, f in sorted(retired.items()) if f in ("/search/updates", "gone")]
    r += ["\n## Moved: use the new URL\n"] + [f"- {B}{p} -> {B}{f}" for p, f in sorted(retired.items()) if f not in ("/search/updates", "gone")]
    (OUT / "01-RETIRED-AND-MOVED.md").write_text("\n".join(r) + "\n", encoding="utf-8")
    print(f"Done: {len(live)} live pages, {len(retired)} retired or moved, {len(rows) + 2} files in {OUT}")
    print(f"{n} pages changed, removed or added since the last run. {len(list(HIST.glob('*--*.md')))} historical copies in {HIST}")


if __name__ == "__main__":
    main()

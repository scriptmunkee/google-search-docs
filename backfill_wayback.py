#!/usr/bin/env python3
"""Fetch older versions of Google's Search docs from the Wayback Machine into history/.

    python3 backfill_wayback.py --only faq            # pages whose URL contains "faq"
    python3 backfill_wayback.py --removed             # only pages that no longer exist
    python3 backfill_wayback.py --quick               # known pages only, skips the slow archive listing
    python3 backfill_wayback.py                       # everything (hours; safe to stop and rerun)

Options: --from 2019   earliest year      --per-year 2   versions to keep per page per year
"""
import argparse, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from html.parser import HTMLParser
import refresh as R

PREFIXES = ["developers.google.com/search/docs/", "developers.google.com/search/reference/", "developers.google.com/search/updates/",
            "developers.google.com/crawling/docs/"]
KNOWN = """appearance/structured-data/how-to appearance/structured-data/sitelinks-searchbox appearance/structured-data/logo
appearance/structured-data/home-activities appearance/structured-data/critic-review appearance/structured-data/job-training
appearance/ai-overviews appearance/notes-and-your-website appearance/mobile-recharge fundamentals/ai-features
advanced/guidelines/webmaster-guidelines advanced/guidelines/link-schemes advanced/guidelines/paid-links
advanced/guidelines/cloaking advanced/guidelines/auto-gen-content advanced/guidelines/overview
advanced/structured-data/how-to advanced/structured-data/sitelinks-searchbox advanced/structured-data/faqpage
advanced/crawling/large-site-managing-crawl-budget advanced/guidelines/auto-generated-content
beginner/seo-starter-guide data-types/faqpage data-types/how-to""".split()
BLOCK = {"p", "div", "section", "tr", "table", "ul", "ol", "dl", "dt", "dd", "aside", "br", "blockquote"}
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "col", "area", "embed", "track", "param", "base"}


class Article(HTMLParser):
    """Turn the article part of a Google developer docs page into plain Markdown."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.depth, self.skip, self.pre, self.h1 = [], 0, 0, 0, ""
        self.inh1 = False

    def handle_starttag(self, t, a):
        cls = dict(a).get("class") or ""
        if t == "h1":
            self.inh1 = True
        if not self.depth:
            if "devsite-article-body" in cls:
                self.depth = 1
            return
        if t not in VOID:
            self.depth += 1
        if self.skip:
            self.skip += t not in VOID
            return
        if t in ("script", "style", "devsite-feedback", "button") and not self.pre:
            self.skip = 1
        elif re.fullmatch(r"h[1-6]", t):
            self.out.append("\n\n" + "#" * int(t[1]) + " ")
        elif t == "pre":
            self.pre += 1
            self.out.append("\n\n```\n")
        elif t == "li":
            self.out.append("\n- ")
        elif t in ("td", "th"):
            self.out.append(" | ")
        elif t in BLOCK and not self.pre:
            self.out.append("\n")

    def handle_endtag(self, t):
        if t == "h1":
            self.inh1 = False
        if not self.depth or t in VOID:
            return
        self.depth -= 1
        if self.skip:
            self.skip -= 1
        elif t == "pre" and self.pre:
            self.pre -= 1
            self.out.append("\n```\n")
        elif re.fullmatch(r"h[1-6]", t) or (t in BLOCK and not self.pre):
            self.out.append("\n")

    def handle_data(self, d):
        if self.inh1:
            self.h1 += d
        if self.depth and not self.skip:
            self.out.append(d if self.pre else re.sub(r"\s+", " ", d))

    def text(self):
        t = re.sub(r"[ \t]+\n", "\n", "".join(self.out))
        return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"


def get(url):
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "search-docs-history/1.0 (personal archive)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                time.sleep(1.5)
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                return ""
        except OSError:
            pass
        time.sleep(15 * (i + 1))
    sys.exit("The Wayback Machine isn't responding. Rerun later: finished pages are skipped.")


def cdx(**q):
    j = get("https://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode(q, doseq=True))
    return json.loads(j)[1:] if j.strip() else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--removed", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--from", dest="start", type=int, default=2019)
    ap.add_argument("--per-year", type=int, default=2)
    a = ap.parse_args()
    live = {R.parse(f.read_text(encoding="utf-8"))[0]["source"].replace(R.B, "") for f in R.OUT.glob("*--*.md")}
    if not live:
        sys.exit("Run refresh.py first.")
    R.HIST.mkdir(exist_ok=True)
    listfile = R.HIST / ".wayback-pages.json"
    listed = json.loads(listfile.read_text()) if listfile.exists() else {}
    paths = set()
    if a.quick:
        paths |= {R.parse(f.read_text(encoding="utf-8"))[0]["source"].replace(R.B, "").split("#")[0] for f in R.HIST.glob("*--*.md")}
        paths |= {"/search/docs/" + x for x in KNOWN}
    for pre in [] if a.quick else PREFIXES:
        if pre not in listed:
            print("Listing archived pages under", pre, flush=True)
            got = set()
            for (u,) in cdx(url=pre, matchType="prefix", output="json", fl="original", collapse="urlkey",
                            filter=["statuscode:200", "mimetype:text/html"]):
                q = urllib.parse.urlparse(u)
                if not q.query and re.fullmatch(r"/[A-Za-z0-9/_-]+", q.path.rstrip("/")):
                    got.add(q.path.rstrip("/"))
            listed[pre] = sorted(got)
            listfile.write_text(json.dumps(listed))
            print("  found", len(got), flush=True)
        paths |= set(listed[pre])
    paths = sorted(p for p in paths | live if a.only.lower() in p.lower() and not (a.removed and p in live))
    donefile = R.HIST / ".wayback-done.json"
    done = json.loads(donefile.read_text()) if donefile.exists() else {}
    print(len(paths), "pages to check")
    for i, p in enumerate(paths, 1):
        key = f"{p}|{a.start}|{a.per_year}"
        if key in done:
            continue
        per, last, saved = {}, None, 0
        for ts, _ in cdx(url="developers.google.com" + p, output="json", fl="timestamp,digest", collapse="digest",
                         filter="statuscode:200", **{"from": str(a.start)}):
            per.setdefault(ts[:4], []).append(ts)
        for y, stamps in sorted(per.items()):
            k = min(a.per_year, len(stamps))
            for ts in sorted({stamps[round(j * (len(stamps) - 1) / max(k - 1, 1))] for j in range(k)}):
                art = Article()
                art.feed(get(f"https://web.archive.org/web/{ts}id_/{R.B}{p}"))
                body = R.clean(art.text())
                flat = re.sub(r"\W+", "", body)
                if len(flat) < 200 or flat == last:
                    continue
                last = flat
                day = f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}"
                title = re.sub(r"\s+", " ", art.h1).strip().replace('"', "'") or p.rsplit("/", 1)[-1]
                R.archive("WAYBACK", p, title, body, "", day, p if p in live else "")
                saved += 1
        done[key] = saved
        donefile.write_text(json.dumps(done))
        print(f"[{i}/{len(paths)}] {p}: {saved} versions", flush=True)
    R.history_index()
    print("Done. See", R.HIST)


if __name__ == "__main__":
    main()

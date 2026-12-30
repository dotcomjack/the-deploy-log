"""Refresh the dataset from deployedbyai.com and regenerate README.md and CITATION.cff from its own metadata.

Run daily by .github/workflows/refresh.yml. The data files are copied byte for byte; every
number in the README is counted from data.json, never typed. A hub page is linked only when
its exact URL is in the record's live sitemap.

The same build writes the record as pages a reader opens in the repository: weeks/<ISO week>.md,
companies/<name>.md and models/<name>.md, each under an index. Every row on them is printed from data.json, with its
source. months/<YYYY-MM>.md, under an index too, prints no row: a month holds too many for one page GitHub renders, so
it counts the month's rows by week and by company, from data.json, and links each week's page.
"""
import csv
import datetime
import html
import http.client
import io
import json
import os
import posixpath
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zoneinfo
from collections import Counter

BASE = "https://deployedbyai.com/log/"
# The record counts the requests it serves, page and data file reads and every MCP tools/call, and files a client that
# names deployedbyai as one of the brand's own tools, not a reader (dcj-newsletter src/publisher/log.ts, ROBOT). This
# build reads /log/, the hub indexes, both data files and the MCP server daily, so every request it sends names itself.
UA = "deployedbyai the-deploy-log-refresh (+https://github.com/dotcomjack/the-deploy-log)"
MCP_UA = UA
REPO = "https://github.com/dotcomjack/the-deploy-log"
INDEXES = (("", "The Deploy Log"), ("company/", "Companies"), ("model/", "Models"),
           ("platform/", "Platforms"), ("week/", "Week by week"), ("month/", "Month by month"),
           ("product/", "AI tools, version by version"), ("ai-coding-tools/", "AI coding tools"),
           ("today/", "AI news today"), ("llm-inference-engines/", "LLM inference engines"),
           ("ai-gateways/", "AI gateways"), ("vector-databases/", "Vector databases"),
           ("langchain-vs-langgraph/", "LangChain vs LangGraph"),
           ("chatgpt-vs-gemini-vs-copilot/", "ChatGPT vs Gemini vs Copilot"),
           ("openai-vs-anthropic/", "OpenAI vs Anthropic"), ("github-vs-gitlab/", "GitHub vs GitLab"),
           ("databricks-vs-snowflake/", "Databricks vs Snowflake"), ("nvidia-vs-amd/", "NVIDIA vs AMD"),
           ("claude-opus-vs-sonnet/", "Claude Opus vs Sonnet"), ("claude-fable-vs-opus/", "Claude Fable vs Opus"),
           ("gemini-argon-vs-carbon/", "Gemini Argon vs Carbon"), ("gpt-sol-vs-terra/", "GPT Sol vs Terra"))
# These three are named in the record's own words. Where the record's front page links one, the README prints that
# link's text, read at build time (index_names); where it does not, the name typed above stands: the page's own
# heading, or for today's page, whose heading goes on to name the day, the front page's link text on 2026-11-19.
# The other nineteen keep the names typed above (llm-inference-engines/, its page's own heading, joined on 2026-11-19;
# ai-gateways/, its page's own heading "AI gateways", joined on 2026-11-23 with deployedbyai proposal round 63 road B;
# vector-databases/, the brand's group name "Vector databases", joined the same day with round 64 road B;
# langchain-vs-langgraph/, its page's own heading "LangChain vs LangGraph", joined the same day with round 65 road A;
# chatgpt-vs-gemini-vs-copilot/, its page's own heading "ChatGPT vs Gemini vs Copilot", joined on 2026-11-24 with round
# 66 road B; openai-vs-anthropic/, its page's own heading "OpenAI vs Anthropic", joined the same day with round 67 road B;
# github-vs-gitlab/, its page's own heading "GitHub vs GitLab", joined the same day with round 68 road B;
# databricks-vs-snowflake/ and nvidia-vs-amd/, their pages' own headings "Databricks vs Snowflake" and "NVIDIA vs AMD",
# joined the same day with round 68's p68-data and p68-chips, road B each; claude-opus-vs-sonnet/, its page's own heading
# "Claude Opus vs Sonnet", joined on 2026-11-25 with round 69's p69-claude, road B; claude-fable-vs-opus/,
# gemini-argon-vs-carbon/ and gpt-sol-vs-terra/, their pages' own headings "Claude Fable vs Opus", "Gemini Argon vs
# Carbon" and "GPT Sol vs Terra", joined the same day with round 70, road B each):
# the front page words them differently, and their lines would move.
FRONT_NAMED = ("product/", "ai-coding-tools/", "today/")
SPDX = {"CC BY 4.0": "CC-BY-4.0"}
ET = zoneinfo.ZoneInfo("America/New_York")
TOP = 15
# The API section's CORS line, and the CORS column of any API directory that lists the record, say this; a data file
# answered with any other access-control-allow-origin stops the build.
CORS = "*"
MEDIA = {"data.json": "application/json", "data.csv": "text/csv"}
CLIP = 160  # the example row cuts a prose string longer than this, and says so
DASHES = ("\u2014", "\u2013")
# What a page under weeks/ or companies/ prints of a row: its text and its two links.
PRINTED = ("company", "subject", "what_shipped", "source", "source_url", "record_url")
ROW = ("Row", "What shipped", "Source")
PAGE_FOLDERS = ("weeks", "months", "companies", "models")
ENCODED = {"|": "%7C", " ": "%20", "(": "%28", ")": "%29", "<": "%3C", ">": "%3E", "\\": "%5C"}
HUB = re.compile(re.escape(BASE) + r"company/([0-9a-f]{12})/([a-z0-9][a-z0-9-]*)/")
MODEL = re.compile(re.escape(BASE) + r"model/([0-9a-f]{12})/([a-z0-9][a-z0-9-]*)/")
# A model page's first section: each company with a row that names the model, by the first of its rows here. It says
# what is measured, a row naming the model, and nothing more: such a row may be a release, a retirement, a price or a
# benchmark, so it is never headed as where the model is available (review round 1 of the model pages, 2026-11-25).
NAMING = "Companies with rows naming it"
# The record pages a month only when it holds this many rows or more (dcj-newsletter log.ts); below it, a month page
# here links no page of the record, and at or above it, only when the live sitemap lists that page too.
MONTH_BAR = 10
NEWEST = 12  # the README's opening list prints this many of its week's rows at most
# The clients whose add step the README prints, and how each step is read (add_steps). The server's page also gives a
# curl for a reader with no client, under the same heading; the README has its own, so that one is not a step here.
ADD_HEAD = "Add it to your agent"
ADD_CLIENTS = (("Claude Code", "claude mcp add"), ("Codex", "codex mcp add"),
               ("VS Code, in .vscode/mcp.json", None))


def get(name):
    """One GET's body, headers and final URL, so a claim about a response is read off the response the file came from."""
    req = urllib.request.Request(BASE + name, headers={"User-Agent": UA})
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                if r.status != 200:
                    sys.exit(f"{name}: HTTP {r.status}")
                return r.read(), r.headers, r.geturl()
        except (urllib.error.URLError, ConnectionError):
            # One retry: a reset handshake was measured on 2026-10-06; a second failure stops the run.
            if attempt == 2:
                raise


def fetch(name):
    return get(name)[0]


def num(n):
    return f"{n:,}"


def long_date(day):
    d = datetime.date.fromisoformat(day) if isinstance(day, str) else day
    return f"{d:%B} {d.day}, {d.year}"


def span(a, b):
    """Two dates the way the record's week pages print them: October 5 to 11, 2026."""
    if a.year != b.year:
        return f"{long_date(a)} to {long_date(b)}"
    if a.month != b.month:
        return f"{a:%B} {a.day} to {b:%B} {b.day}, {b.year}"
    return f"{a:%B} {a.day} to {b.day}, {b.year}"


def rows_word(n):
    return f"{num(n)} row" if n == 1 else f"{num(n)} rows"


def and_list(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def added_et(r):
    """When the row entered the record, on New York's clock, the day the record's own pages print."""
    return datetime.datetime.fromisoformat(r["added_at"].replace("Z", "+00:00")).astimezone(ET)


def cell(text):
    text = re.sub(r"\s+", " ", text).strip()  # a newline in a cell would end its table row
    return (text.replace("\\", "\\\\").replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
            .replace("`", "\\`").replace("<", "&lt;"))


def link(text, url):
    return f"[{cell(text)}]({url})" if url else cell(text)


def prose(text):
    """Row text on the pages under weeks/ and companies/. cell() stays as it is, so the README's bytes do not move;
    these pages print every row's own sentence, where emphasis, a strikethrough, a tag or math would redraw it."""
    text = re.sub(r"\s+", " ", text).strip().replace("&", "&amp;")
    text = re.sub(r"([\\*_\[\]`~|])", r"\\\1", text).replace("<", "&lt;").replace(">", "&gt;")
    # Measured on GitHub's renderer on 2026-11-04: two dollar signs in one cell render as math ('($2)$' did), a
    # backslash or &#36; does not stop it and a span around each sign does. Signs in two cells never pair, so a
    # lone one stays bare.
    return text.replace("$", "<span>$</span>") if text.count("$") > 1 else text


def dest(url):
    """A URL as a link's destination on the pages. A pipe would end its table cell, and a space, a bracket or a
    backslash can end the link early, so those seven are percent encoded and nothing else is touched."""
    return "".join(ENCODED.get(ch, ch) for ch in url)


def plink(text, url):
    return f"[{prose(text)}]({dest(url)})"


def keyed(url):
    """A page of the record as the pages here link it. The record counts a visit by its ?k= key, and record_url in
    the data files carries theirs, ?k=data: a reader who comes from a page here did not come from the data files."""
    return (url[:-len("?k=data")] if url.endswith("?k=data") else re.split(r"[?#]", url, maxsplit=1)[0]) + "?k=repo"


def dashed(r):
    """True for a row whose printed text or links carry an em dash or an en dash. The pages print neither, and one
    row's punctuation must not stop the daily refresh, so such a row is left out of them and named, as the dated
    release's notes do."""
    return any(d in (r.get(k) or "") for k in PRINTED for d in DASHES)


def ahead(r, today):
    """True for a row whose publisher's date has not yet come in New York. The record keeps that date in the data,
    labels the row 'Undated until its day', and prints no date for it until that day; nothing built here may either."""
    return bool(r.get("published_date")) and r["published_date"] > today.isoformat()


def check_ahead(text, rows, today, name):
    """Stops the build when the README prints, as a row's date, a publisher's date that has not come in New York:
    in the data's own words, alone in a table's cell, as a line of the opening list dates its row, or as the end of the
    range the record is listed over. The open week's own sentence may name such a day (it runs to its Sunday), and so
    may a UTC stamp that opens with it."""
    for day in sorted({r["published_date"] for r in rows if ahead(r, today)}):
        if (f'"published_date": "{day}"' in text or f"| {day} |" in text
                or f" Published {long_date(day)}. Source: [" in text
                or re.search(r"Rows are listed from [^.]*? to " + re.escape(long_date(day)) + ", each", text)):
            sys.exit(f"{name} prints {day}, a publisher's date that has not yet come in New York")


def listed(r):
    """The date a row is listed for: the publisher's date, otherwise its edition's date."""
    return r.get("published_date") or r.get("edition_date")


def row_day(r):
    """The day the record files a row under, its rowDay (dcj-newsletter src/publisher/day.ts), by which the record's
    week and month pages list it: a wire row's publisher's date; a row an edition carried, that edition's date, even
    where the row keeps its publisher's date too; with neither, the New York day the row entered the record. On
    2026-11-28 edition 62 carried Inkling 2 Mini on Ollama, published 2026-11-21, and the record's week of 23 November
    lists it, so a week or a month here files rows by this day and never by listed()."""
    if not r.get("kind"):
        sys.exit(f"row {r.get('row_key')} carries no kind, so the day the record files it under cannot be read")
    if r["kind"] == "backfill" and r.get("published_date"):
        return r["published_date"][:10]
    if r.get("edition_date"):
        return r["edition_date"][:10]
    return added_et(r).date().isoformat()


def iso_week(day):
    y, w, _ = datetime.date.fromisoformat(day).isocalendar()
    return f"{y}-W{w:02d}"


def anchors(page, kind, locs):
    """Hub URLs of one kind linked from a page, keyed by their link text, kept only if the sitemap lists them."""
    found = {}
    for href, inner in re.findall(r'<a[^>]+href="(/log/' + kind + r'/[^"]+/)"[^>]*>(.*?)</a>', page, flags=re.S):
        url = "https://deployedbyai.com" + href
        name = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", inner))).strip()
        if url in locs and name:
            found[name] = url
    return found


def index_names(front):
    """The name the record's front page links each FRONT_NAMED index page by, keyed by URL. A page it does not link
    is left out, and so is link text that is empty or carries a dash, which would stop the README: the name typed in
    INDEXES stands for those, so the front page's wording never stops the daily refresh."""
    found = {}
    for p in FRONT_NAMED:
        m = re.search(r'<a[^>]+href="/log/' + re.escape(p) + r'"[^>]*>(.*?)</a>', front, flags=re.S)
        name = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip() if m else ""
        if name and not any(d in name for d in DASHES):
            found[BASE + p] = name
    return found


def hubs():
    """What the live sitemap lists, plus lane and company hub URLs keyed by the name the record links them by, and
    the names its front page links index pages by."""
    locs = set(re.findall(r"<loc>([^<]+)</loc>", fetch("sitemap.xml").decode("utf-8")))
    if BASE not in locs:
        sys.exit("sitemap.xml does not list the record itself")
    front = fetch("").decode("utf-8")
    lanes = anchors(front, "lane", locs)
    companies = anchors(fetch("company/").decode("utf-8"), "company", locs) if BASE + "company/" in locs else {}
    return locs, lanes, companies, index_names(front)


def model_hubs(locs):
    """The record's model pages as {id: (name, url)}: each page its model index links that the live sitemap lists,
    keyed by the 12 hexadecimal characters of its URL (the id a row's models field carries) and named by the index's
    link text. The index is read only when the sitemap lists it; model/newest/, which it links too, is no model's
    page."""
    if BASE + "model/" not in locs:
        return {}
    found = {}
    for name, url in anchors(fetch("model/").decode("utf-8"), "model", locs).items():
        m = MODEL.fullmatch(url)
        if m and m.group(1) not in found:
            found[m.group(1)] = (name, url)
    return found


def mcp_post(body, what):
    """One JSON-RPC body POSTed to the record's MCP server, and its answer parsed."""
    req = urllib.request.Request(BASE + "mcp", data=body, method="POST", headers={
        "User-Agent": MCP_UA, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
            break
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            # One retry, as fetch() does; a second failure stops the run before any file is written.
            if attempt == 2:
                sys.exit(f"mcp {what}: {e}")
    try:
        return json.loads(raw.decode("utf-8"))
    except ValueError as e:
        sys.exit(f"mcp {what}: the answer is not JSON ({e!r})")


def mcp_tools():
    """The record's MCP server and its tools as the server itself lists them, so the README never types a tool name."""
    answer = mcp_post(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).encode("utf-8"), "tools/list")
    try:
        tools = answer["result"]["tools"]
    except (KeyError, TypeError) as e:
        sys.exit(f"mcp tools/list: no tools in the answer ({e!r})")
    check_tools(tools)
    return tools


def default_ua_refused():
    """True when deployedbyai.com refuses Python's default User-Agent on data.csv, False when it serves it, None unread."""
    # A GET of one byte, the method pandas uses, not a HEAD, which a site may answer differently.
    req = urllib.request.Request(BASE + "data.csv", headers={
        "User-Agent": f"Python-urllib/{sys.version_info[0]}.{sys.version_info[1]}", "Range": "bytes=0-0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status not in (200, 206)
    except urllib.error.HTTPError as e:
        return e.code == 403 or None
    except (urllib.error.URLError, ConnectionError, TimeoutError):
        return None


def answered(url, ok, accept=None, opener=urllib.request.urlopen):
    """The body of one GET of a surface the README may leave out, when it answers 200 with a media type ok() takes,
    else None, and why, on stderr. Its own request, as latest_release() makes, since get() stops the run on any
    answer but 200; no retry and a short timeout, so a surface that hangs cannot run the refresh past its limit."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, **({"Accept": accept} if accept else {})})
    try:
        with opener(req, timeout=15) as r:
            media = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            if r.status == 200 and ok(media):
                return r.read(5_000_000)  # capped: about 140 KB is the largest read live, on 2026-12-03
            why = f"HTTP {r.status} with Content-Type {media or 'none'}"
    except urllib.error.HTTPError as e:
        why = f"HTTP {e.code}"
    except (OSError, http.client.HTTPException) as e:  # a refused or reset connection, a TLS failure, a body cut short
        why = " ".join(repr(e).split())
    print(f"::warning::{url}" + (f" (Accept: {accept})" if accept else "")
          + f" answered {why}, so the README leaves out what it says of it", file=sys.stderr)
    return None


def other_ways(opener=urllib.request.urlopen):
    """The README's lines for the surfaces the record serves beside its data files and MCP server. A line is printed
    only when this build fetched its surface, saw it answer 200 with the media type the line names, and found in the
    body what the line says of it; one that did not is left out, named on stderr, and never stops the build. The
    OpenAPI version is read off the document, and no number is typed. [] when none answered."""
    site = re.match(r"https://[^/]+/", BASE).group(0)
    as_json = lambda m: m == "application/json" or m.endswith("+json")
    as_xml = lambda m: m in ("application/xml", "text/xml") or m.endswith("+xml")
    plain = lambda m: m == "text/plain"
    markdown = lambda m: m == "text/markdown"
    fetched = lambda url, ok, accept=None: answered(url, ok, accept, opener)
    text = lambda body: body.decode("utf-8", "replace")

    def left(url, why):
        print(f"::warning::{url} {why}, so the README leaves out what it says of it", file=sys.stderr)

    def parsed(body):
        try:
            got = json.loads(body)
        except (ValueError, RecursionError):  # a body cut at the cap, bytes that are not UTF-8, or nesting too deep
            return {}
        return got if isinstance(got, dict) else {}

    def headed(body):
        """True when a Markdown body carries a level one heading line, so an empty 200 never counts."""
        return any(s.startswith("# ") for s in text(body).splitlines())

    lines = []
    url = BASE + "feed.xml"
    body = fetched(url, as_xml)
    if body is not None:
        xml = text(body)
        # Split on the closing tag, never a lazy match across the body, so a feed of opening tags with no closers costs
        # one pass and not one per tag.
        opened = len(re.findall(r"<item\b", xml))
        items = [seg[seg.rfind("<item"):] for seg in xml.split("</item>")[:-1] if "<item" in seg]

        def described(seg):
            start = seg.find("<description>")
            end = seg.find("</description>", start) if start >= 0 else -1
            return end >= 0 and "SOURCE &lt;a href=" in seg[start:end]
        sourced = sum(1 for seg in items if described(seg))
        if items and len(items) == opened and sourced == len(items):
            lines.append(f"- `{url}`: every new row of The Deploy Log, each with its source, as RSS.")
        else:
            left(url, f"carries {sourced} of {len(items)} item(s) with a SOURCE link in its description")
    url = BASE + "feed.json"
    body = fetched(url, as_json)
    if body is not None:
        entries = parsed(body).get("items")
        entries = entries if isinstance(entries, list) else []
        linked = sum(1 for i in entries
                     if isinstance(i, dict) and re.match(r"https?://", str(i.get("external_url") or "")))
        if entries and linked == len(entries):
            lines.append(f"- `{url}`: every new row of The Deploy Log, each with its source, as a JSON Feed.")
        else:
            left(url, f"carries {linked} of {len(entries)} item(s) with an http(s) external_url")
    url = site + "openapi.json"
    body = fetched(url, as_json)
    if body is not None:
        doc = parsed(body)
        version, paths = doc.get("openapi"), doc.get("paths")
        need = [BASE[len(site) - 1:] + p for p in ("data.json", "feed.json", "feed.xml", "status.json")]
        missing = [p for p in need if not isinstance(paths, dict) or p not in paths]
        if not (isinstance(version, str) and re.fullmatch(r"\d+(\.\d+)*", version)):
            left(url, "names no OpenAPI version")
        elif missing:
            left(url, f"describes no {', '.join(missing)}")
        else:
            lines.append(f"- `{url}`: the data, the feeds and the status file, as an OpenAPI {version} document.")
    url = site + "llms.txt"
    body = fetched(url, plain)
    index = text(body) if body is not None else ""
    if body is not None:
        if (index.startswith("# ") and f"]({BASE})" in index and f"]({BASE}feed" in index
                and f"]({BASE}data" in index):
            lines.append(f"- `{url}`: the site's index (llms.txt format): The Deploy Log's pages, feeds and files, "
                         f"each linked.")
        else:
            left(url, f"does not open with a heading and link {BASE}, {BASE}feed and {BASE}data")
    url = site + "llms-full.txt"
    body = fetched(url, plain)
    if body is not None:
        full = text(body)
        first = index.splitlines()[0] if index.strip() else None
        named = first is not None and first in full.splitlines()
        mcp = f"]({BASE}mcp)" in full
        rows = re.search(re.escape(BASE) + r"[0-9a-f]{12}/", full) is not None
        if named and mcp and rows:
            lines.append(f"- `{url}`: the site's index, the MCP server's description and rows of The Deploy Log, "
                         f"in one file.")
        else:
            left(url, f"holds the index's first line: {named}, a link to {BASE}mcp: {mcp}, a row's link: {rows}")
    url = BASE + "status.json"
    body = fetched(url, as_json)
    if body is not None:
        newest = parsed(body).get("newest_row_at")
        if isinstance(newest, str) and newest:
            lines.append(f"- `{url}`: the status file, how current the record is.")
        else:
            left(url, "names no newest_row_at")
    url = BASE + "index.md"
    body = fetched(url, markdown)
    if body is not None and not headed(body):
        left(url, "carries no Markdown heading line")
    elif body is not None:
        neg = fetched(BASE, markdown, "text/markdown")
        asked = neg is not None and headed(neg)
        listed = any(s.startswith("- Markdown:") and "index.md" in s for s in index.splitlines())
        if index and not listed:
            left(site + "llms.txt", "has no line starting '- Markdown:' that names index.md")
        lines.append(f"- Markdown: `{url}` is the front page of The Deploy Log in Markdown"
                     + (f", and `{BASE}` answers the same to a request whose Accept header puts `text/markdown` first"
                        if asked else "") + "."
                     + (" The site's `llms.txt` names the kinds of page that answer in Markdown." if listed else ""))
    if not lines:
        return []
    return ["### Other ways to read it", "", "Each address here answered, with no key, when this file was built:", "",
            *lines, ""]


SLUG = r"(?![a-z0-9-]{65})[a-z0-9]+(?:-[a-z0-9]+)*"   # a server's name: 64 characters at most


def names_server(step, command):
    """The add step as a reader may run it, or None: the one shape its client's command has here, whole, at the server's
    own address, so no other word, program or address rides along; or, for a client added in a file (command None), JSON
    that says one server at that address and nothing else, written out again from what was read, never the page's text."""
    if command:
        shape = {"claude mcp add": rf"claude mcp add --transport http {SLUG} {re.escape(BASE)}mcp",
                 "codex mcp add": rf"codex mcp add {SLUG} --url {re.escape(BASE)}mcp"}.get(command)
        return step if shape and re.fullmatch(shape, step) else None
    try:
        got = json.loads(step)
    except (ValueError, RecursionError):
        return None
    servers = got.get("servers") if isinstance(got, dict) else None
    slug = next(iter(servers), "") if isinstance(servers, dict) else ""
    ok = re.fullmatch(SLUG, slug) and got == {"servers": {slug: {"type": "http", "url": BASE + "mcp"}}}
    return json.dumps(got, indent=2) if ok else None


def add_steps(opener=urllib.request.urlopen):
    """The README's lines that add the MCP server to a client, each step read off the server's own page at build time,
    so the README cannot drift from it. The label is ADD_CLIENTS' own, matched whole, so nothing else on the page's label
    line is ever printed. A step that is not there or fails names_server() is left out and named on stderr, and with none
    left there are no lines. None when the page itself
    did not answer: the README then does not link it either. The page is read here once, without the ?k=mcp the README
    links it by, which this daily robot must not count as a visit."""
    url = BASE + "mcp/"
    # Asked twice at most: one reset is no reason to drop the steps for a day.
    body = next((b for b in (answered(url, lambda m: m == "text/html", None, opener) for _ in range(2)) if b is not None), None)
    if body is None:
        return None
    part = body.decode("utf-8", "replace").partition(f">{ADD_HEAD}</h2>")[2].partition("<h2")[0]
    given = [(html.unescape(label).strip(), html.unescape(step).strip()) for label, step in
             re.findall(r"<p[^>]*>([^<]*)</p>\s*<pre[^>]*><code[^>]*>([^<]*)</code></pre>", part)]
    out = []
    for client, command in ADD_CLIENTS:
        step = next((step for label, step in given if label == client), "")
        step = names_server(step, command)
        if step is None:
            print(f"::warning::{url} gives no step for {client} that names {BASE}mcp as this build reads one, so the "
                  f"README leaves it out", file=sys.stderr)
            continue
        out += [f"{client}:", "", "```sh" if command else "```json", *step.split("\n"), "```", ""]
    return ["To add it to an agent, each step as the server's page gives it:", "", *out] if out else []


def server_lines(url, tools, steps):
    """The opening of the README's Ask it from an agent, down to its table of tools: the sentence that names the
    server, the steps add_steps() read, and the table's lead, on the first sentence's line when there is no step."""
    named = (f"The record answers over the Model Context Protocol at `{url}mcp`: "
             + ("read only, " if all((t.get("annotations") or {}).get("readOnlyHint") is True for t in tools) else "")
             + "over Streamable HTTP (POST), with no key.")
    page = ("" if steps is None else
            f" ([the server's page]({url}mcp/?k=mcp) also names the protocol versions it speaks)")
    lead = f"Its tools, as the server lists them{page}:"
    return [named, "", *steps, lead, ""] if steps else [f"{named} {lead}", ""]


def check_tools(tools):
    names = [t.get("name") for t in tools]
    if len(tools) < 3 or not all(names) or not all(t.get("description") for t in tools):
        sys.exit(f"mcp tools/list returned {len(tools)} tool(s), or one without a name or description")
    if "search_deployments" not in names:
        sys.exit("mcp tools/list has no search_deployments, the tool the README's example calls")


def example_answer(call, args, tools, rows):
    """The README's tools/call, made with the very body it prints, and the answer cut to its first row. Returns the
    answer to print and how many objects and lines were cut. Refuses an argument the tool's own schema does not list,
    an error, no row, more rows than asked, a row without its URLs, or rows that data.json does not hold."""
    schema = next(t for t in tools if t["name"] == "search_deployments").get("inputSchema") or {}
    known, need = set(schema.get("properties") or {}), set(schema.get("required") or [])
    if not set(args) <= known or not need <= set(args):
        sys.exit(f"search_deployments lists arguments {sorted(known)}, {sorted(need)} required; the README's call "
                 f"sends {sorted(args)}")
    answer = mcp_post(call.encode("utf-8"), "tools/call")
    if "error" in answer or (answer.get("result") or {}).get("isError"):
        sys.exit(f"mcp tools/call answered an error: {json.dumps(answer)[:300]}")
    try:
        items = answer["result"]["structuredContent"]["items"]
        lines = answer["result"]["content"][0]["text"].split("\n")
    except (KeyError, IndexError, TypeError, AttributeError) as e:
        sys.exit(f"mcp tools/call: no rows in the answer ({e!r})")
    if not 1 <= len(items) <= args["limit"]:
        sys.exit(f"mcp tools/call answered {len(items)} row(s) to {json.dumps(args)}")
    if not all(i.get("id") and i.get("source_url") and i.get("record_url") for i in items):
        sys.exit("mcp tools/call answered a row without its id, source_url or record_url")
    if not {i["id"] for i in items} & {r["row_key"] for r in rows}:
        sys.exit("mcp tools/call answered no row that data.json holds")
    # The text carries one line per row after a count line; keep it to the line that names the first row's record_url.
    kept = next((n + 1 for n, line in enumerate(lines) if items[0]["record_url"] in line), len(lines))
    shown = json.loads(json.dumps(answer))
    shown["result"]["structuredContent"]["items"] = items[:1]
    shown["result"]["content"][0]["text"] = "\n".join(lines[:kept])
    return shown, len(items) - 1, len(lines) - kept


def release_line(tag, url):
    """The README's sentence about the newest dated release. kept_release() reads the same sentence back."""
    return (f"The newest dated release, [{tag}]({url}), carries `data.csv` and `data.json` as "
            f"files; every release is at {REPO}/releases")


def kept_release(text):
    """The release a README already names, read back out of its own sentence, or None when it carries none. A tag
    and a URL count only when they print that sentence again byte for byte, so a kept line never moves."""
    for m in re.finditer(r"^The newest dated release, \[([^\]\n]+)\]\(([^)\s]+)\), .*$", text, flags=re.M):
        if release_line(*m.groups()) == m.group(0):
            return m.group(1), m.group(2), {"data.csv", "data.json"}
    return None


def latest_release(opener=urllib.request.urlopen, pause=time.sleep, readme_path="README.md", token=None):
    """The newest dated release of this repository and the names of its files. The request carries the token the
    environment holds (GITHUB_TOKEN, or GH_TOKEN) when it holds one, and is tried twice; a token GitHub refuses (401)
    is left off the second try, since the endpoint is public. A 404 is an answer, not an outage: the repository has no
    release, and the line is left out. When GitHub does not answer at all, the release the README on disk already
    names is kept, so one failed request never takes its sentence out (the README is read where the build writes it,
    the working directory). None only when there is no release or no such sentence to keep. A release that was not
    read is said in one ::warning:: line and never stops the build: a stopped run would skip the day's data."""
    if token is None:
        token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "").strip()
    why = ""
    for attempt in (1, 2):
        req = urllib.request.Request("https://api.github.com/repos/dotcomjack/the-deploy-log/releases/latest",
                                     headers={"User-Agent": UA, "Accept": "application/vnd.github+json"})
        if token:
            req.add_unredirected_header("Authorization", f"Bearer {token}")  # never carried on to a redirect
        try:
            with opener(req, timeout=30) as r:
                rel = json.loads(r.read().decode("utf-8"))
            return rel["tag_name"], rel["html_url"], {a["name"] for a in rel.get("assets") or []}
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            why = " ".join(repr(e).split())
            if e.code == 401:
                token = ""
        except (urllib.error.URLError, ConnectionError, TimeoutError, KeyError, TypeError, ValueError) as e:
            why = " ".join(repr(e).split())
        if attempt == 1:
            pause(3)
    try:
        with open(readme_path, encoding="utf-8") as f:
            kept = kept_release(f.read())
    except (OSError, ValueError):
        kept = None
    print(f"::warning::the newest release was not read from GitHub ({why}); "
          + (f"the README keeps the release line it had, naming {kept[0]}" if kept
             else "the README had no release line to keep, so it carries none"))
    return kept


def arguments(tool):
    """A tool's arguments in words, from its own input schema: each name, marked where it is required."""
    schema = tool.get("inputSchema") or {}
    need = set(schema.get("required") or [])
    return ", ".join(f"`{k}`" + (" (required)" if k in need else "")
                     for k in (schema.get("properties") or {})) or "none"


def json_type(v):
    return ("boolean" if isinstance(v, bool) else "number" if isinstance(v, (int, float)) else
            "string" if isinstance(v, str) else "array" if isinstance(v, list) else
            "object" if isinstance(v, dict) else "null")


def api(d, served, refused, today):
    """The API section. Each header it prints is read off the response the data files were copied from, and each
    sentence holds only while its check here, in validate() or in check_csv() passes."""
    for name, media in MEDIA.items():
        headers, final = served[name]
        if not final.startswith("https://"):
            sys.exit(f"{name}: answered from {final}, not over HTTPS")
        if (headers.get("Content-Type") or "").split(";")[0].strip().lower() != media:
            sys.exit(f"{name}: Content-Type {headers.get('Content-Type')!r}, not {media}")
        if headers.get("Access-Control-Allow-Origin") != CORS:
            sys.exit(f"{name}: access-control-allow-origin {headers.get('Access-Control-Allow-Origin')!r}, "
                     f"the README says {CORS!r}")
    rows = d["rows"]
    if not all(list(r) == d["fields"] for r in rows):
        sys.exit("a row in data.json is not keyed by exactly its fields, in their order")
    url, total = d["url"], d["count"]
    ctype = {n: served[n][0]["Content-Type"] for n in MEDIA}
    out = ["## API", "",
           "Two GET endpoints return the whole record, every row in one response. A row's fields are described in "
           "the [Data dictionary](#data-dictionary). The record also answers over the Model Context Protocol: see "
           "[Ask it from an agent](#ask-it-from-an-agent).", "",
           "| Method | URL | Content-Type | Returns |", "|---|---|---|---|",
           f"| GET | {url}data.json | `{ctype['data.json']}` | One JSON object, with the keys below |",
           f"| GET | {url}data.csv | `{ctype['data.csv']}` | The {num(total)} rows as CSV, under a header line of "
           f"the field names |", "",
           "- Auth: none. A GET that carries no key, token or cookie answers 200.",
           "- HTTPS: yes.",
           f"- CORS: both answer with `access-control-allow-origin: {CORS}`."]
    if refused:
        out.append("- User-Agent: send your own. deployedbyai.com refuses Python's default one "
                   "([Load it](#load-it)).")
    # Meanings checked: fields against data.csv's header (check_csv), dictionary and count (validate), rows above.
    said = {"fields": f"The {num(len(d['fields']))} field names, in the order of `data.csv`'s header",
            "dictionary": f"{num(len(d['dictionary']))} objects, a `name` and a `description` per field: the "
                          f"[Data dictionary](#data-dictionary)",
            "count": f"{num(total)}, the number of objects in `rows`",
            "rows": f"{num(len(rows))} objects, one per row, each keyed by the names in `fields`, in that order"}

    def holds(k, v):
        if k in said:
            return said[k]
        if isinstance(v, str):
            return cell(v)
        if isinstance(v, dict):
            return "Keys " + ", ".join(f"`{x}`" for x in v)
        return f"{num(len(v))} items" if isinstance(v, list) else cell(json.dumps(v))

    out += ["", "`data.json` holds these keys, in this order:", "",
            "| Key | Type | Holds |", "|---|---|---|"]
    out += [f"| `{k}` | {json_type(v)} | {holds(k, v)} |" for k, v in d.items()]
    # The example is a row whose day has come: one dated ahead would print, as data, a day the record does not print.
    shown = next((r for r in rows if not ahead(r, today)), None)
    if shown is None:
        sys.exit("every row in data.json carries a publisher's date that has not yet come in New York")
    which = "" if shown is rows[0] else " whose publisher's date has come in New York"
    first = {k: v[:CLIP].rsplit(" ", 1)[0] + "..." if isinstance(v, str) and len(v) > CLIP and " " in v[:CLIP] else v
             for k, v in shown.items()}
    out += ["", f"Example: the first object in `rows`{which}, as `data.json` served it when this file was built on "
                f"{long_date(today)} (ET)"
            + (f". A string longer than {CLIP} characters is cut here and ends in `...`:" if first != shown else ":"),
            "", "```json", json.dumps(first, indent=2, ensure_ascii=False), "```", ""]
    return out


def validate(d, today):
    rows = d["rows"]
    if len(rows) != d["count"]:
        sys.exit(f"data.json count {d['count']} but {len(rows)} rows")
    if not rows:
        sys.exit("data.json has no rows")
    if not all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", listed(r) or "") for r in rows):
        sys.exit("a row has no ISO date")
    # The README says a row is filed by its edition's date where an edition carried it and otherwise by its
    # publisher's: a row rowDay files by another day (the day it entered the record, or a wire row's publisher's
    # date beside an edition it also carried) would make that sentence untrue, so it stops the build.
    if any(row_day(r) != (r.get("edition_date") or r.get("published_date")) for r in rows):
        sys.exit("a row is filed by a day other than the README's rule names: its edition's date, else its publisher's")
    if not all(r.get("source_url") and r.get("record_url") for r in rows):
        sys.exit("a row has no source_url or record_url")
    # An edition that carries a wire row keeps the publisher's date on it (8 rows in edition 57, 2026-10-24); it is
    # listed by that date, as the record's own openings list it. Both dates on a row no edition carried is refused.
    if any(r.get("published_date") and r.get("edition_date") and not r.get("edition_n") for r in rows):
        sys.exit("a row carries both a publisher's date and an edition's date but no edition number")
    if any(bool(r.get("edition_n")) != bool(r.get("edition_date")) for r in rows):
        sys.exit("a row carries an edition number without its edition's date, or the reverse")
    if not all(re.fullmatch(r"\d{4}-\d{2}-\d{2}T.+Z", r.get("added_at") or "") for r in rows):
        sys.exit("a row has no UTC added_at")
    if not all(r.get("company") and r.get("subject") for r in rows):
        sys.exit("a row has no company or subject")
    if any(r.get("lane") is None and not r.get("edition_n") for r in rows):
        sys.exit("a row in no lane was carried by no edition")
    if not all(re.fullmatch(r"[0-9a-f]{12}", r.get("row_key") or "") for r in rows):
        sys.exit("a row_key is not 12 lowercase hexadecimal characters")
    # A row no edition carried reads 'Published' and its date, except while that date has not come in New York:
    # then it carries the record's own words in its place (the dictionary's date_label), and must not read Published.
    if not all(r["date_label"].startswith(f"Edition {r['edition_n']}, ") if r.get("edition_n")
               else r["date_label"].startswith("Published ") != ahead(r, today) for r in rows):
        sys.exit("a date_label does not match the row's date")
    names = [e.get("name") for e in d.get("dictionary") or []]
    if names != d["fields"] or not all(e.get("description") for e in d["dictionary"]):
        sys.exit("data.json dictionary does not describe exactly its fields")
    lane_words = d["dictionary"][names.index("lane")]["description"]
    if any(r.get("lane") and r["lane"] not in lane_words for r in rows):
        sys.exit("a row's lane is not one the dictionary names")
    if d["license"]["name"] not in SPDX:
        sys.exit(f"license {d['license']['name']!r} has no SPDX id here")


def company_lead(wc):
    """Who shipped the most this week, from the counts alone: the engine's companyLead (dcj-newsletter log.ts), so the
    README and the week page say the same sentence. One company shipped it, or all of them; every company tied names
    them all with 'each'; otherwise the top tier, then the next, named at three or fewer and counted above that."""
    tiers = sorted(set(wc.values()), reverse=True)
    tier = lambda n: sorted((c for c in wc if wc[c] == n), key=lambda c: (c.casefold(), c))
    first = tier(tiers[0])
    if len(wc) == 1:
        return f"{first[0]} shipped {'it' if tiers[0] == 1 else f'all {num(tiers[0])}'}."
    if len(first) == len(wc):
        return f"{and_list(first)} shipped {rows_word(tiers[0])} each."
    each = " each" if len(first) > 1 else ""
    second = tier(tiers[1])
    then = (f"{and_list(second)} with {num(tiers[1])}" + (" each" if len(second) > 1 else "") if len(second) <= 3
            else f"{num(len(second))} companies with {num(tiers[1])} each")
    return f"{and_list(first)} shipped the most, {rows_word(tiers[0])}{each}, then {then}."


def listed_lead(n_rows, n_pub, wc, when):
    """The opening a week and a month share: every word a count, a company's name or the span they cover."""
    return (f"{rows_word(n_rows)} {'is' if n_rows == 1 else 'are'} listed for {when} in The Deploy Log, from "
            f"{num(len(wc))} {'company' if len(wc) == 1 else 'companies'}. {company_lead(wc)} {num(n_pub)} "
            f"{'carries' if n_pub == 1 else 'carry'} a publisher's date and {num(n_rows - n_pub)} "
            f"{'is' if n_rows - n_pub == 1 else 'are'} placed by their edition.")


def week_paragraph(n_rows, n_pub, wc, monday, sunday, built_on):
    """The README's opening sentence for the newest week: every word a count, a company's name or a date."""
    text = listed_lead(n_rows, n_pub, wc, span(monday, sunday))
    if built_on:
        text += (f" The week runs to Sunday, {long_date(sunday)}, and was still in progress when this file was "
                 f"built on {long_date(built_on)} (ET).")
    return text


def month_paragraph(n_rows, n_pub, wc, first, last, built_on):
    """A month page's opening, worded as a week's: every word a count, a company's name or a date."""
    text = listed_lead(n_rows, n_pub, wc, f"{first:%B %Y}")
    if built_on:
        text += (f" The month runs to {long_date(last)}, and was still in progress when this file was built on "
                 f"{long_date(built_on)} (ET).")
    return text


def company_paragraph(name, n, dates, late=0, lead=None):
    """A company page's opening: every word a count, the company's name or a date. dates are the publisher's dates
    among its n rows that have come in New York, oldest first; late is how many more have not. Those are counted,
    since the rows carry them, and never printed: a day or a range here is one that has come. A model page passes its
    own first sentence as lead (model_lead), and the dates read the same."""
    k = len(dates) + late
    text = lead or f"{rows_word(n)} in The Deploy Log {'is' if n == 1 else 'are'} filed under {prose(name)}."
    if not k:
        return text + (" It is placed by its edition." if n == 1 else " Every one is placed by its edition.")
    if n == 1 and late:
        return text + " It carries a publisher's date, which has not yet come in New York."
    if not dates:
        when = ""
    elif dates[0] != dates[-1]:
        when = f", from {long_date(dates[0])} to {long_date(dates[-1])}"
    elif late:
        when = f", {num(len(dates))} on {long_date(dates[0])}"  # 'all on' would be untrue of the dates still to come
    else:
        when = f", {long_date(dates[0])}" if k == 1 else f", all on {long_date(dates[0])}"
    tail = ("" if not late else " That date has not yet come in New York." if k == 1
            else f" {num(late)} of those dates {'has' if late == 1 else 'have'} not yet come in New York.")
    if k == n:
        return text + f" {'It carries' if n == 1 else 'Every one carries'} a publisher's date{when}.{tail}"
    rest = "1 is placed by its edition" if n - k == 1 else f"{num(n - k)} are placed by their edition"
    return (text + f" {num(k)} {'carries' if k == 1 else 'carry'} a publisher's date{when}{',' if when else ''} "
                   f"and {rest}.{tail}")


def model_lead(name, n, companies):
    """A model page's first sentence, in the order of the record's own model pages: its rows, their companies, its
    name."""
    return (f"{rows_word(n)} in The Deploy Log from {num(companies)} {'company' if companies == 1 else 'companies'} "
            f"{'names' if n == 1 else 'name'} {prose(name)}.")


def first_listed(mine, today):
    """Each company among a model page's rows, by the first of them it lists: the earliest publisher's date that has
    come in New York; where none has, the earliest edition that carried one of them, which dates nothing; where its
    only dates have not come, the record's own words for them. As (company, cell, rows), dated companies first by day,
    then those placed by an edition by its day, then the rest, each then by name."""
    out = []
    for c in {r["company"] for r in mine}:
        own = [r for r in mine if r["company"] == c]
        come = sorted(r["published_date"] for r in own if r.get("published_date") and not ahead(r, today))
        placed = sorted((r for r in own if not r.get("published_date")),
                        key=lambda r: (r["edition_date"], r["edition_n"]))
        if come:
            out.append(((0, come[0]), c, come[0], len(own)))
        elif placed:
            ed = placed[0]
            out.append(((1, ed["edition_date"]), c, f"Edition {ed['edition_n']}, {ed['edition_date']}", len(own)))
        else:
            out.append(((2, ""), c, "Undated until its day", len(own)))
    return [(c, when, n) for _, c, when, n in sorted(out, key=lambda x: (x[0], x[1].casefold(), x[1]))]


def available_line(firsts):
    """What stands over a model page's table of companies: why a company is in it, and the rule its First listed
    column is read by, each clause of that rule only where a company is listed by it."""
    text = ("A company is listed when one of its rows names the model, and each row says what shipped. First listed "
            "is the earliest publisher's date among the company's rows here that has come in New York")
    if any(when.startswith("Edition ") for _, when, _ in firsts):
        text += ("; a company whose rows carry none is listed by the earliest edition that carried one, which is not "
                 "the day it shipped")
    if any(when == "Undated until its day" for _, when, _ in firsts):
        text += "; a company whose only dates have not yet come reads Undated until its day"
    return text + "."


def placed_line(n, where=""):
    """What stands over a table of rows no publisher dated: an edition's Saturday is not the day a thing shipped."""
    if n == 1:
        return (f"1 row carries no publisher's date in the record and is listed{where} by the date of the edition "
                f"that carried it, which is not the day it shipped.")
    return (f"{num(n)} rows carry no publisher's date in the record and are listed{where} by the date of the edition "
            f"that carried them, which is not the day they shipped.")


def carried_line(n):
    """What stands over a week's table of rows an edition of that week carried with a publisher's date in another
    week: the week lists them by the edition, as the record's own week page does, and both dates are in the row."""
    if n == 1:
        return ("1 row carries a publisher's date in another week and is listed in this week by the date of the "
                "edition that carried it.")
    return (f"{num(n)} rows carry a publisher's date in another week and are listed in this week by the date of the "
            f"edition that carried them.")


def ahead_line(n, page=False):
    """How many rows carry a publisher's date that has not come: over their table on a page, or in the README's
    paragraph about the record, where it is left out when there is none."""
    if not n:
        return ""
    lead = f"{rows_word(n)} {'carries' if n == 1 else 'carry'} a publisher's date that has not yet come in New York"
    if page:
        return (f"{lead}. The record prints no date for {'it' if n == 1 else 'them'} until that day, and neither "
                f"does this page.")
    return f"{lead}, and {'is' if n == 1 else 'are'} listed from that day."


def left_line(keys, more=False, where="page"):
    """A page that prints fewer rows than its opening counts says which, so a reader can make the two numbers meet.
    more is for a week's rows under a company name that carries a dash: its opening can neither name nor rank that
    company, so it counts them here instead, and the week's rows still sum. where is what left them out."""
    named = and_list([f"`{k}`" for k in keys])
    if more:
        # One clause for where the row counts and one for where it is not, so the sentence does not say both at once
        # (review round 2): the index's Rows cell for the week holds it, this page's tables do not.
        return (f"{'1 more row counts' if len(keys) == 1 else f'{num(len(keys))} more rows count'} in this week but "
                f"{'is' if len(keys) == 1 else 'are'} left out of this page for a dash in "
                f"{'its' if len(keys) == 1 else 'their'} company's name, and {'is' if len(keys) == 1 else 'are'} in "
                f"`data.csv` as {named}.")
    if len(keys) == 1:
        return f"1 of these rows is left out of this {where} for a dash in its text, and is in `data.csv` as {named}."
    return (f"{num(len(keys))} of these rows are left out of this {where} for a dash in their text, and are in "
            f"`data.csv` as {named}.")


def index_lead(n, paged, things, thing, order, rest):
    """An index's opening: how many of the record's weeks or companies have a page there, and so a page here."""
    if n == 1:
        return f"The 1 {thing} has a page there, and it is listed here."
    if paged == n:
        return f"Each of the {num(n)} {things} has a page there, and each is listed here, {order}."
    has = ("1 has a page there, and it is listed here" if paged == 1
           else f"{num(paged)} have a page there, and each is listed here, {order}")
    return f"Of the {num(n)} {things}, {has}. The rows of {rest} are in `data.csv`."


def pages_line(wk, paged):
    """The README's one paragraph about the pages beside it: each link only when this build wrote its file."""
    here = [f"[{label}]({path})" for label, path in (("week by week", "weeks/README.md"),
                                                     ("month by month", "months/README.md"),
                                                     ("company by company", "companies/README.md"),
                                                     ("model by model", "models/README.md")) if path in paged]
    if not here:
        return None
    this = f"weeks/{wk}.md"
    return ((f"Every row of this week, with its source: [{this}]({this}). " if this in paged else "")
            + f"The record {and_list(here)}.")


def github_release(r):
    """True for a row whose source is a release page on github.com, told by the address's host and path."""
    return re.match(r"https?://github\.com/(?:[^?#]*/)?releases/", r["source_url"], flags=re.I) is not None


def opening_list(week_rows, today):
    """The README's list of what its week shipped: the rows whose source is not a GitHub release, the newest into the
    record first, NEWEST at most, and [] when the week has none. Its lead counts what it prints and what that is cut
    from. A row is dated as the week's own page files it: by its publisher's date once that has come in New York, else
    by the edition that carried it, else by no day. One that carries a dash is counted and named, not printed (dashed)."""
    pool = sorted((r for r in week_rows if not github_release(r)), key=lambda r: (added_et(r), r["row_key"]),
                  reverse=True)
    pick = pool[:NEWEST]
    lines = []
    for r in pick:
        if dashed(r):
            continue
        when = (f"Published {long_date(r['published_date'])}" if r.get("published_date") and not ahead(r, today)
                else f"Edition {r['edition_n']}, {long_date(r['edition_date'])}" if r.get("edition_n")
                else "Undated until its day")
        site = re.match(r"https?://(?:www\.)?([^/?#]+)", r["source_url"], flags=re.I)
        text = [r["company"], r["subject"], r.get("what_shipped") or r["subject"],
                site.group(1) if site else "its page"]
        company, subject, shipped, source = map(prose, text)
        if "".join(text).count("$") > 1:
            # A line here is one run of text, not a table's cells, so two signs in two fields would pair as math too.
            company, subject, shipped = (re.sub(r"(?<!<span>)\$", "<span>$</span>", s)
                                         for s in (company, subject, shipped))
        lines.append(f"- {company}: [{subject}]({dest(keyed(r['record_url']))}). {shipped} {when}. "
                     f"Source: [{source}]({dest(r['source_url'])})")
    if not lines:
        return []
    order = "by the time each entered the record"
    lead = ("The week's 1 row that is not a GitHub release:" if len(pool) == 1 else
            f"The week's {num(len(pool))} rows that are not GitHub releases, newest first {order}:"
            if len(pick) == len(pool) else
            f"The {num(len(pick))} newest of the week's {num(len(pool))} rows that are not GitHub releases, {order}:")
    left = [r["row_key"] for r in pick if dashed(r)]
    return [lead, "", *lines, ""] + ([left_line(left, where="list"), ""] if left else [])


def files_lines(paged):
    """The README's Files bullets for the four folders, each only when this build wrote pages into it. A month page
    prints no row, so its bullet says what it does print, and never stands for 'the same way'."""
    how = "every row with its source and its page in the record"
    out, said = [], False
    for folder, thing in (("weeks", "week"), ("months", "month"), ("companies", "company"), ("models", "model")):
        if f"{folder}/README.md" not in paged:
            continue
        if folder == "months":
            out.append("- `months/`: one page per month the record lists, its rows counted by week and by company, "
                       "each week linked to its page")
            continue
        out.append(f"- `{folder}/`: one page per {thing} the record lists, {'the same way' if said else how}")
        said = True
    return out


def indexes(locs, names):
    """The README's Indexes section: a line for each index page the live sitemap lists and none for one it does not,
    with the number of pages the sitemap lists under that index's own URL where there is one. names is what
    index_names read off the record's front page; an index it holds no name for carries the one typed in INDEXES."""
    idx = [(BASE + p, names.get(BASE + p) or label) for p, label in INDEXES if BASE + p in locs]
    if not idx:
        return []
    out = ["## Indexes", ""]
    for u, label in idx:
        n = sum(1 for x in locs if x.startswith(u) and x != u and u != BASE)
        out.append(f"- {link(label, u)}" + (f": {num(n)} pages listed in the record's sitemap" if n else ""))
    return out + [""]


def week_days(wk):
    monday = datetime.date.fromisocalendar(int(wk[:4]), int(wk[6:]), 1)
    return monday, monday + datetime.timedelta(days=6)


def month_days(mo):
    """A month's first and last day, from its YYYY-MM."""
    first = datetime.date.fromisoformat(mo + "-01")
    return first, (first.replace(day=28) + datetime.timedelta(days=4)).replace(day=1) - datetime.timedelta(days=1)


def company_files(companies, by_company, hub=HUB, kind=("company", "companies")):
    """The page each company gets here, named by the last segment of its hub URL, the name the record files it
    under. Two companies with one segment both carry their hub's id too, and so does a segment that would stand
    in for the folder's index. A model's page is named the same way from its page's URL (hub=MODEL), keyed by id."""
    parts = {}
    for c, url in companies.items():
        # A name that carries a dash has every row left out (dashed), so there is no page for it to head.
        if c in by_company and not any(d in c for d in DASHES):
            m = hub.fullmatch(url)
            if not m:
                sys.exit(f"{url} is not a {kind[0]} page as the record links them: {kind[0]}/<12 hexadecimal "
                         f"characters>/<name>/")
            parts[c] = m.groups()
    taken = Counter(slug for _, slug in parts.values())
    files = {c: f"{slug}-{key}.md" if taken[slug] > 1 or slug == "readme" else f"{slug}.md"
             for c, (key, slug) in parts.items()}
    if len(set(files.values())) != len(files):
        sys.exit(f"two {kind[1]} would share one page under {kind[1]}/")
    return files


def named_firms(rows):
    """Rows by the company they are filed under, leaving out a company whose name carries a dash: no page here can
    name it. A month page's opening and table of companies and the month index's Companies cell all count by this."""
    return Counter(r["company"] for r in rows if not any(d in r["company"] for d in DASHES))


def table(cols, lines, right=()):
    rule = "".join("---:|" if i in right else "---|" for i in range(len(cols)))
    return ["| " + " | ".join(cols) + " |", "|" + rule, *lines, ""]


def table_lines(text):
    """The rows a page's tables print: every line that opens with a pipe, less each table's header and its rule."""
    lines = text.split("\n")
    rule = lambda s: re.fullmatch(r"\|[-:|]+\|", s) is not None
    return [s for i, s in enumerate(lines)
            if s.startswith("|") and not rule(s) and not (i + 1 < len(lines) and rule(lines[i + 1]))]


# Each index's count beside its Rows cell, as (column, what it counts, how to count it from a page's rows).
INDEX_COUNTS = {
    "weeks": (3, "rows with a publisher's date", lambda mine: sum(1 for r in mine if r.get("published_date"))),
    "months": (2, "companies", lambda mine: len(named_firms(mine))),
    "companies": (2, "rows with a publisher's date", lambda mine: sum(1 for r in mine if r.get("published_date"))),
    "models": (2, "companies", lambda mine: len({r["company"] for r in mine})),
}


def reconcile(out, rows, cfile, today, mfile=None):
    """Every sum the pages print, read back off their text before a file is written: a page prints each of its
    rows once or names it as left out, an index's Rows cell is its page's count, a model page's table of companies
    counts the rows it prints, a month page's tables by week and by company each sum to the month's rows, each count
    in those tables, in a month's opening and in an index's other column is the record's own, a link
    between pages lands on a page this build wrote, nothing carries a dash, and no day that has not come in New York
    is printed as a day heading, in a date cell or in a company's or a model's opening."""
    for path in out:
        # main() writes these paths and clears what it did not write, so none may reach outside the four folders.
        if not re.fullmatch(r"(weeks|months|companies|models)/[A-Za-z0-9][A-Za-z0-9-]*\.md", path):
            sys.exit(f"{path} is not a page under weeks/, months/, companies/ or models/")
    own = {f"companies/{f}": [r for r in rows if r["company"] == c] for c, f in cfile.items()}
    own.update({f"models/{f}": [r for r in rows if i in (r.get("models") or [])] for i, f in (mfile or {}).items()})
    own.update({p: [r for r in rows if iso_week(row_day(r)) == p[6:-3]]
                for p in out if p.startswith("weeks/") and p != "weeks/README.md"})
    # A month page prints no row, only counts of them, so it is read back apart from the pages that print rows.
    mown = {p: [r for r in rows if row_day(r)[:7] == p[7:-3]]
            for p in out if p.startswith("months/") and p != "months/README.md"}
    late = sorted({r["published_date"] for r in rows if ahead(r, today)})
    # A company as a page's table of companies prints it: linked where it has a page here.
    firm = lambda c: plink(c, f"../companies/{cfile[c]}") if c in cfile else prose(c)

    def each(path, said, want, what):
        """A table's lines against the record, one key at a time, stopping on the first that is off: said is
        {key: line}, want is {key: (name, count)}, and the count is a line's last cell."""
        for key in [*said, *(k for k in want if k not in said)]:
            got = re.split(r"(?<!\\)\|", said[key].strip("|"))[-1].strip() if key in said else "no"
            name, n = want.get(key, (key, 0))
            if got != num(n):
                sys.exit(f"{path} counts {got} {what.format(name)}, the record holds {num(n)}")

    for path, text in out.items():
        if any(d in text for d in DASHES):
            sys.exit(f"{path} would carry an em dash or an en dash")
        lines = text.split("\n")
        for day in late:
            # A week's own range may name such a day (it runs to its Sunday); a heading, a cell or a company's
            # opening that does is a row's date, which the record does not print yet.
            if (any(s.startswith("## ") and long_date(day) in s or s.startswith("|") and f"| {day} |" in s
                    for s in lines) or path.startswith(("companies/", "models/")) and long_date(day) in lines[2]):
                sys.exit(f"{path} prints {day}, a publisher's date that has not yet come in New York")
        folder = path.split("/")[0]
        # prose() escapes a row's own brackets, so an unescaped link to a .md file is one this build made.
        for target in re.findall(r"(?<!\\)\]\(([^):\s]+\.md)\)", text):
            if posixpath.normpath(f"{folder}/{target}") not in out:
                sys.exit(f"{path} links {target}, a page this build did not write")
        if path in mown:
            # Its table of weeks counts every row of the month; its table of companies leaves out a company whose
            # name carries a dash, and the page names those rows instead.
            n = len(mown[path])
            more = sum(1 for r in mown[path] if any(d in r["company"] for d in DASHES))
            for head, by, extra in (("Weeks", "week", 0), ("Companies", "company", more)):
                part = text.partition(f"\n## {head}\n")[2].partition("\n## ")[0]
                counted = [re.split(r"(?<!\\)\|", s.strip("|"))[-1].strip() for s in table_lines(part)]
                if not all(re.fullmatch(r"[\d,]+", c) for c in counted) or sum(
                        int(c.replace(",", "")) for c in counted) + extra != n:
                    sys.exit(f"{path} counts {', '.join(counted) or 'no'} rows by {by}"
                             f"{f' and leaves out {extra}' if extra else ''}, the record holds {n}")
            # Then each count on its own, so two miscounts that cancel still stop the build.
            wks = Counter(iso_week(row_day(r)) for r in mown[path])
            weeks_part = text.partition("\n## Weeks\n")[2].partition("\n## ")[0]
            each(path, {re.search(r"\d{4}-W\d{2}", s.split("|")[1]).group(0): s for s in table_lines(weeks_part)},
                 {wk: (wk, n) for wk, n in wks.items()}, "rows in {}")
            wc = named_firms(mown[path])
            firms_part = text.partition("\n## Companies\n")[2].partition("\n## ")[0]
            each(path, {re.split(r"(?<!\\)\|", s.strip("|"))[0].strip(): s for s in table_lines(firms_part)},
                 {firm(c): (c, n) for c, n in wc.items()}, "rows for {}")
            m = re.match(r"([\d,]+) rows? (?:is|are) listed for .+? in The Deploy Log, from ([\d,]+) compan",
                         text.split("\n")[2])
            opens, holds = ((m.group(1), m.group(2)) if m else None), (num(sum(wc.values())), num(len(wc)))
            if opens != holds:
                sys.exit(f"{path} opens with {' rows from '.join(opens) if opens else 'no count'} companies, the "
                         f"record holds {holds[0]} from {holds[1]}")
            continue
        printed = table_lines(text)
        if path in own and folder == "models":
            # A model page's first table is a line per company, each with its rows here; the rows follow it.
            head, _, rest = text.partition(f"\n## {NAMING}\n")
            by, _, after = rest.partition("\n## ")
            printed = table_lines(head + ("\n## " + after if after else ""))
            counted = [re.split(r"(?<!\\)\|", s.strip("|"))[-1].strip() for s in table_lines(by)]
            if not all(re.fullmatch(r"[\d,]+", n) for n in counted) or sum(
                    int(n.replace(",", "")) for n in counted) != len(printed):
                sys.exit(f"{path} counts {', '.join(counted) or 'no'} rows by company and prints {len(printed)}")
            each(path, {re.split(r"(?<!\\)\|", s.strip("|"))[0].strip(): s for s in table_lines(by)},
                 {firm(c): (c, n) for c, n in Counter(r["company"] for r in own[path] if not dashed(r)).items()},
                 "rows for {}")
        if path in own:
            gone = sum(1 for r in own[path] if dashed(r))
            if len(printed) + gone != len(own[path]):
                sys.exit(f"{path} prints {len(printed)} rows and leaves out {gone}, the record holds "
                         f"{len(own[path])}")
            continue
        said, also = {}, {}
        col, what, count = INDEX_COUNTS[folder]
        for line in printed:
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip("|"))]
            m = re.match(r"\[.*\]\(([^):\s]+\.md)\)", cells[0])
            said[f"{folder}/{m.group(1)}" if m else line] = cells[2 if folder == "weeks" else 1]
            also[f"{folder}/{m.group(1)}" if m else line] = cells[col] if col < len(cells) else None
        mine_of = {p: mine for p, mine in {**own, **mown}.items() if p.startswith(folder + "/")}
        want = {p: num(len(mine)) for p, mine in mine_of.items()}
        if said != want:
            off = sorted(p for p in set(said) | set(want) if said.get(p) != want.get(p))
            sys.exit(f"{path} and its pages disagree on the rows of {len(off)}: {', '.join(off[:5])}")
        # The index's other count, each line on its own: rows with a publisher's date, or companies.
        for p, got in also.items():
            if got != num(count(mine_of[p])):
                sys.exit(f"{path} counts {got} {what} for {p}, the record holds {num(count(mine_of[p]))}")


def pages(rows, locs, companies, today, models=None):
    """The record as pages a reader opens in the repository, as {path: text}, and the row_keys left out of them.
    One page per ISO week, one per company and one per model ({id: (name, url)}, model_hubs), each only where the
    sitemap lists that page of the record, one per calendar month that holds a row, and an index of each. A row no
    publisher dated is never listed under a day: it sits under its edition, apart. Nor is a row whose publisher's
    date has not come in New York: it sits under the record's own words for it, undated."""
    models = models or {}
    by_company = Counter(r["company"] for r in rows)
    by_week = Counter(iso_week(row_day(r)) for r in rows)
    by_model = Counter(i for r in rows for i in dict.fromkeys(r.get("models") or []))
    cfile = company_files(companies, by_company)
    # A model whose name carries a dash has no page here, as a company's does not: its heading would carry it.
    mfile = company_files({i: u for i, (n, u) in models.items() if not any(d in n for d in DASHES)}, by_model, MODEL,
                          ("model", "models"))
    nameable = lambda r: not any(d in r["company"] for d in DASHES)
    # Zero padded, so this is oldest first. A week with no row whose company can be named has no opening to print.
    weeks = sorted(w for w in {iso_week(row_day(r)) for r in rows if nameable(r)} if f"{BASE}week/{w}/" in locs)
    newest = lambda day: -datetime.date.fromisoformat(day).toordinal()
    by_name = lambda r: (r["company"].casefold(), r["company"], r["subject"], r["row_key"])
    firm = lambda r: (plink(r["company"], f"../companies/{cfile[r['company']]}") if r["company"] in cfile
                      else prose(r["company"]))
    cells = lambda r: " | ".join((plink(r["subject"], keyed(r["record_url"])),
                                  prose(r.get("what_shipped") or r["subject"]),
                                  plink(r.get("source") or r["source_url"], r["source_url"])))
    edition = lambda r: f"Edition {r['edition_n']}, {r['edition_date']}"
    out = {}

    def parts(mine):
        """A page's rows as it prints them: those under a publisher's date that has come, those whose date has
        not, those placed by their edition, and the keys of the rows it leaves out."""
        shown = [r for r in mine if not dashed(r)]
        return ([r for r in shown if r.get("published_date") and not ahead(r, today)],
                [r for r in shown if ahead(r, today)], [r for r in shown if not r.get("published_date")],
                [r["row_key"] for r in mine if dashed(r)])

    for i, wk in enumerate(weeks):
        monday, sunday = week_days(wk)
        every = [r for r in rows if iso_week(row_day(r)) == wk]
        mine = [r for r in every if nameable(r)]
        more = [r["row_key"] for r in every if not nameable(r)]
        dated, late, placed, left = parts(mine)
        # A row an edition of this week carried keeps its publisher's date, which may fall in another week: it is
        # listed here, where the record's week page lists it, beside both dates and under no day of another week.
        other = [r for r in dated if iso_week(r["published_date"]) != wk]
        dated = [r for r in dated if iso_week(r["published_date"]) == wk]
        same = "The same rows are on " + plink("this week's page of the record", keyed(f"{BASE}week/{wk}/")) + "."
        # The nearest week with a page here, which is not always the week next to this one.
        for label, near in (("Before it", weeks[i - 1:i]), ("After it", weeks[i + 1:i + 2])):
            if near:
                same += f" {label}: {plink(span(*week_days(near[0])), near[0] + '.md')}."
        text = [f"# What shipped in AI, week of {long_date(monday)}", "",
                week_paragraph(len(mine), sum(1 for r in mine if r.get("published_date")),
                               Counter(prose(r["company"]) for r in mine), monday, sunday,
                               today if monday <= today <= sunday else None), ""]
        text += ([left_line(left), ""] if left else []) + ([left_line(more, True), ""] if more else []) + [same, ""]
        for day in sorted({r["published_date"] for r in dated}, reverse=True):
            d = datetime.date.fromisoformat(day)
            text += [f"## {d:%A}, {long_date(d)}", ""] + table(("Company",) + ROW, [
                f"| {firm(r)} | {cells(r)} |" for r in sorted((r for r in dated if r["published_date"] == day),
                                                              key=by_name)])
        if late:
            text += ["## Undated until its day", "", ahead_line(len(late), True), ""] + table(
                ("Company",) + ROW, [f"| {firm(r)} | {cells(r)} |" for r in sorted(late, key=by_name)])
        if other:
            other.sort(key=lambda r: (newest(r["edition_date"]), newest(r["published_date"])) + by_name(r))
            text += ["## Published in another week", "", carried_line(len(other)), ""] + table(
                ("Edition", "Published", "Company") + ROW,
                [f"| {edition(r)} | {r['published_date']} | {firm(r)} | {cells(r)} |" for r in other])
        if placed:
            placed.sort(key=lambda r: (newest(r["edition_date"]),) + by_name(r))
            text += ["## Placed by their edition", "", placed_line(len(placed), " in this week"), ""] + table(
                ("Edition", "Company") + ROW, [f"| {edition(r)} | {firm(r)} | {cells(r)} |" for r in placed])
        out[f"weeks/{wk}.md"] = "\n".join(text)

    # One page per calendar month, filed by the same day as the weeks (row_day). It prints no row: a month holds too
    # many for one page GitHub renders, so it counts them by week and by company and links each week's page, where
    # every row is printed with its source. A month with no row whose company can be named has no opening to print.
    by_month = Counter(row_day(r)[:7] for r in rows)
    months = sorted({row_day(r)[:7] for r in rows if nameable(r)})
    firm_of = lambda c: plink(c, f"../companies/{cfile[c]}") if c in cfile else prose(c)
    for i, mo in enumerate(months):
        first, last = month_days(mo)
        every = [r for r in rows if row_day(r)[:7] == mo]
        mine = [r for r in every if nameable(r)]
        more = [r["row_key"] for r in every if not nameable(r)]
        wc = named_firms(every)
        text = [f"# What shipped in AI, {first:%B %Y}", "",
                month_paragraph(len(mine), sum(1 for r in mine if r.get("published_date")),
                                Counter(prose(r["company"]) for r in mine), first, last,
                                today if first <= today <= last else None), ""]
        if more:
            # Its table of weeks counts these rows; its opening and its table of companies cannot name their company.
            text += [f"{'1 more row is' if len(more) == 1 else f'{num(len(more))} more rows are'} counted in the "
                     f"weeks below but not in this opening or the companies below, for a dash in "
                     f"{'its' if len(more) == 1 else 'their'} company's name, and {'is' if len(more) == 1 else 'are'} "
                     f"in `data.csv` as {and_list([f'`{k}`' for k in more])}.", ""]
        near = []
        if len(every) >= MONTH_BAR and f"{BASE}month/{mo}/" in locs:
            near.append("The same rows are on "
                        + plink("this month's page of the record", keyed(f"{BASE}month/{mo}/")) + ".")
        # The nearest month with a page here, which is not always the month next to this one.
        for label, other in (("Before it", months[i - 1:i]), ("After it", months[i + 1:i + 2])):
            if other:
                near.append(f"{label}: {plink(f'{month_days(other[0])[0]:%B %Y}', other[0] + '.md')}.")
        text += [" ".join(near), ""] if near else []
        by_wk = Counter(iso_week(row_day(r)) for r in every)
        days = {wk: week_days(wk) for wk in by_wk}
        text += ["## Weeks", ""]
        if any(m < first or s > last for m, s in days.values()):
            text += ["A week that runs into another month is counted here by its rows filed in this month.", ""]
        text += table(("Week", "Monday to Sunday", "Rows in this month"), [
            f"| {plink(wk, f'../weeks/{wk}.md') if wk in weeks else wk} | {days[wk][0].isoformat()} to "
            f"{days[wk][1].isoformat()} | {num(by_wk[wk])} |" for wk in sorted(by_wk, reverse=True)], (2,))
        text += ["## Companies", "", "Ordered by rows in this month, then by name.", ""] + table(
            ("Company", "Rows in this month"),
            [f"| {firm_of(c)} | {num(wc[c])} |" for c in sorted(wc, key=lambda c: (-wc[c], c.casefold(), c))], (1,))
        # Where each row is printed, said only as far as it is true: a week without a page here prints none, and a
        # week page names, and does not print, a row whose text or company name carries a dash.
        paged = [wk for wk in by_wk if wk in weeks]
        named = any(dashed(r) or not nameable(r) for r in every if iso_week(row_day(r)) in paged)
        tail = ", or named there where it is left out." if named else "."
        if len(paged) == len(by_wk):
            where = "Every row of this month, with its source, is listed on the week pages linked above" + tail
        elif paged:
            where = ("Every row of this month in a week linked above, with its source, is listed on that week's page"
                     + tail + " A week named without a link has no page here, and its rows are in `data.csv`.")
        else:
            where = "No week of this month has a page here, and its rows are in `data.csv`."
        text += [where, ""]
        out[f"months/{mo}.md"] = "\n".join(text)

    for c, file in cfile.items():
        mine = [r for r in rows if r["company"] == c]
        dated, late, placed, left = parts(mine)
        come = sorted(r["published_date"] for r in mine if r.get("published_date") and not ahead(r, today))
        text = [f"# {prose(c)} in The Deploy Log", "",
                company_paragraph(c, len(mine), come, sum(1 for r in mine if ahead(r, today))), ""]
        text += ([left_line(left), ""] if left else []) + [
            f"The same rows are on {plink(f'the {c} page of the record', keyed(companies[c]))}.", ""]
        for month in sorted({r["published_date"][:7] for r in dated}, reverse=True):
            text += [f"## {datetime.date.fromisoformat(month + '-01'):%B %Y}", ""] + table(("Date",) + ROW, [
                f"| {r['published_date']} | {cells(r)} |"
                for r in sorted((r for r in dated if r["published_date"][:7] == month),
                                key=lambda r: (newest(r["published_date"]), r["subject"], r["row_key"]))])
        if late:
            text += ["## Undated until its day", "", ahead_line(len(late), True), ""] + table(
                ROW, [f"| {cells(r)} |" for r in sorted(late, key=lambda r: (r["subject"], r["row_key"]))])
        if placed:
            placed.sort(key=lambda r: (newest(r["edition_date"]), r["subject"], r["row_key"]))
            text += ["## Placed by their edition", "", placed_line(len(placed)), ""] + table(
                ("Edition",) + ROW, [f"| {edition(r)} | {cells(r)} |" for r in placed])
        out[f"companies/{file}"] = "\n".join(text)

    for i, file in mfile.items():
        name, url = models[i]
        mine = [r for r in rows if i in (r.get("models") or [])]
        dated, late, placed, left = parts(mine)
        come = sorted(r["published_date"] for r in mine if r.get("published_date") and not ahead(r, today))
        lead = model_lead(name, len(mine), len({r["company"] for r in mine}))
        text = [f"# {prose(name)}", "",
                company_paragraph(name, len(mine), come, sum(1 for r in mine if ahead(r, today)), lead), ""]
        text += ([left_line(left), ""] if left else []) + [
            f"The same rows are on {plink(f'the {name} page of the record', keyed(url))}.", ""]
        firsts = first_listed([r for r in mine if not dashed(r)], today)
        firm_of = lambda c: plink(c, f"../companies/{cfile[c]}") if c in cfile else prose(c)
        if firsts:
            text += [f"## {NAMING}", "", available_line(firsts), ""] + table(
                ("Company", "First listed", "Rows"), [f"| {firm_of(c)} | {when} | {num(n)} |" for c, when, n in firsts],
                (2,))
        for month in sorted({r["published_date"][:7] for r in dated}, reverse=True):
            text += [f"## {datetime.date.fromisoformat(month + '-01'):%B %Y}", ""] + table(("Date", "Company") + ROW, [
                f"| {r['published_date']} | {firm(r)} | {cells(r)} |"
                for r in sorted((r for r in dated if r["published_date"][:7] == month),
                                key=lambda r: (newest(r["published_date"]),) + by_name(r))])
        if late:
            text += ["## Undated until its day", "", ahead_line(len(late), True), ""] + table(
                ("Company",) + ROW, [f"| {firm(r)} | {cells(r)} |" for r in sorted(late, key=by_name)])
        if placed:
            placed.sort(key=lambda r: (newest(r["edition_date"]),) + by_name(r))
            text += ["## Placed by their edition", "", placed_line(len(placed)), ""] + table(
                ("Edition", "Company") + ROW, [f"| {edition(r)} | {firm(r)} | {cells(r)} |" for r in placed])
        out[f"models/{file}"] = "\n".join(text)

    if weeks:
        pub_week = Counter(iso_week(row_day(r)) for r in rows if r.get("published_date"))
        lines = []
        for wk in reversed(weeks):
            monday, sunday = week_days(wk)
            lines.append(f"| {plink(wk, wk + '.md')}{' (in progress)' if monday <= today <= sunday else ''} | "
                         f"{monday.isoformat()} to {sunday.isoformat()} | {num(by_week[wk])} | {num(pub_week[wk])} | "
                         f"{plink('page', keyed(f'{BASE}week/{wk}/'))} |")
        rest = "the other week" if len(by_week) - len(weeks) == 1 else "the other weeks"
        out["weeks/README.md"] = "\n".join(
            ["# The Deploy Log, week by week", "",
             index_lead(len(by_week), len(weeks), "ISO weeks that hold a row in the record",
                        "ISO week that holds a row in the record", "newest first", rest), ""]
            + table(("Week", "Monday to Sunday", "Rows", "With a publisher's date", "In the record"), lines, (2, 3)))
    if months:
        lines = []
        for mo in reversed(months):
            first, last = month_days(mo)
            firms = len(named_firms(r for r in rows if row_day(r)[:7] == mo))
            lines.append(f"| {plink(mo, mo + '.md')}{' (in progress)' if first <= today <= last else ''} | "
                         f"{num(by_month[mo])} | {num(firms)} |")
        n, paged = len(by_month), len(months)
        if n == 1:
            lead = "The 1 calendar month that holds a row in the record has a page here."
        elif paged == n:
            lead = f"Each of the {num(n)} calendar months that hold a row in the record has a page here, newest first."
        else:
            rest = "the other month" if n - paged == 1 else "the other months"
            has = "1 has a page here" if paged == 1 else f"{num(paged)} have a page here, newest first"
            lead = (f"Of the {num(n)} calendar months that hold a row in the record, {has}. The rows of {rest} are "
                    f"in `data.csv`.")
        out["months/README.md"] = "\n".join(
            ["# The Deploy Log, month by month", "", lead, ""]
            + table(("Month", "Rows", "Companies"), lines, (1, 2)))
    if cfile:
        lines = []
        for c in sorted(cfile, key=lambda c: (-by_company[c], c.casefold(), c)):
            mine = [r for r in rows if r["company"] == c and r.get("published_date")]
            come = sorted(r["published_date"] for r in mine if not ahead(r, today))
            first, last = (come[0], come[-1]) if come else ("none", "none")
            lines.append(f"| {plink(c, cfile[c])} | {num(by_company[c])} | {num(len(mine))} | {first} | {last} | "
                         f"{plink('page', keyed(companies[c]))} |")
        rest = "the other one" if len(by_company) - len(cfile) == 1 else "the others"
        out["companies/README.md"] = "\n".join(
            ["# The Deploy Log, company by company", "",
             index_lead(len(by_company), len(cfile), "companies the record files a row under",
                        "company the record files a row under", "by rows, then by name", rest), ""]
            + table(("Company", "Rows", "With a publisher's date", "First", "Latest", "In the record"), lines,
                    (1, 2)))
    if mfile:
        firms = {i: len({r["company"] for r in rows if i in (r.get("models") or [])}) for i in mfile}
        lines = [f"| {plink(models[i][0], mfile[i])} | {num(by_model[i])} | {num(firms[i])} | "
                 f"{plink('page', keyed(models[i][1]))} |"
                 for i in sorted(mfile, key=lambda i: (-firms[i], -by_model[i], models[i][0].casefold(),
                                                       models[i][0], i))]
        rest = "the other one" if len(by_model) - len(mfile) == 1 else "the others"
        out["models/README.md"] = "\n".join(
            ["# The Deploy Log, model by model", "",
             index_lead(len(by_model), len(mfile), "models the record's rows name", "model the record's rows name",
                        "by companies, then by rows, then by name", rest), "",
             f"The record lists its model pages on {plink('its model index', keyed(BASE + 'model/'))}.", ""]
            + table(("Model", "Rows", "Companies", "In the record"), lines, (1, 2)))
    reconcile(out, rows, cfile, today, mfile)
    return out, [r["row_key"] for r in rows if dashed(r)]


def write_pages(made, root="."):
    """Writes the pages, then removes each .md in weeks/, months/, companies/ and models/ that this build did not
    write: a week, a month, a company or a model that left the sitemap or the record has no page here either.
    Nothing else is removed."""
    for folder in PAGE_FOLDERS:
        # Made even when empty: the workflow stages the folders by name, and git refuses one that is not there.
        os.makedirs(os.path.join(root, folder), exist_ok=True)
    for path, text in made.items():
        with open(os.path.join(root, *path.split("/")), "wb") as f:
            f.write(text.encode("utf-8"))
    for folder in PAGE_FOLDERS:
        for name in os.listdir(os.path.join(root, folder)):
            full = os.path.join(root, folder, name)
            if name.endswith(".md") and f"{folder}/{name}" not in made and os.path.isfile(full):
                os.remove(full)


def selftest_pages():
    """The pages under weeks/ and companies/, built from rows made here, no network: what a reader would see wrong
    in a cell, an opening at a count of one, a link, a file name, a sum, or a file left behind."""
    def row(n, company, subject, pub=None, ed=None, shipped=None, source="Src", url=None):
        key = f"{n:012x}"
        return {"row_key": key, "kind": "backfill" if ed is None else "edition_row", "company": company,
                "subject": subject, "published_date": pub,
                "what_shipped": f"{subject} shipped." if shipped is None else shipped, "source": source,
                "edition_n": ed and ed[0], "edition_date": ed and ed[1], "source_url": f"http://example.com/{n}",
                "record_url": url or f"{BASE}{key}/x/?k=data"}

    def stops(fn):
        try:
            fn()
        except SystemExit as e:
            return str(e.code)
        return "did not stop"

    # Three weeks hold a row and the sitemap lists two; four companies hold a row and three have a hub, two of them
    # under one last segment; Ghost has a hub and no row. Row 5 carries an en dash, row 2 a key that is not ?k=data.
    rows = [row(1, "Beta", "Beta one", "2026-11-04", shipped="Beta one costs $5/$6 per 1M tokens."),
            row(2, "alpha", "Small alpha", "2026-11-04", url=f"{BASE}000000000002/x/?ref=1"),
            row(3, "Alpha", "Alpha three", "2026-11-03", shipped="", source=""),
            row(4, "Gamma", "Gamma four", ed=(59, "2026-11-07")),
            row(5, "Alpha", f"Alpha {DASHES[1]} five", "2026-11-04"),
            row(6, "Alpha", "Alpha six", "2026-10-27"),
            row(7, "Alpha", "Alpha seven", "2026-10-13"),
            row(8, "Alpha", "Alpha nine", ed=(56, "2026-10-17")),
            row(9, "Alpha", "Alpha eight", ed=(56, "2026-10-17"))]
    hubs_ = {"Alpha": f"{BASE}company/aaaaaaaaaaaa/alpha/", "Beta": f"{BASE}company/bbbbbbbbbbbb/same/",
             "Gamma": f"{BASE}company/cccccccccccc/same/", "Ghost": f"{BASE}company/dddddddddddd/ghost/"}
    locs = {BASE, f"{BASE}week/2026-W45/", f"{BASE}week/2026-W42/"} | set(hubs_.values())
    today = datetime.date(2026, 11, 4)
    try:
        made, left = pages(rows, locs, hubs_, today)
    except SystemExit as e:
        return [("the pages build from the rows made here and reconcile", False, str(e.code))]
    w45, w42, alpha = (made.get(p, "") for p in ("weeks/2026-W45.md", "weeks/2026-W42.md", "companies/alpha.md"))
    heads = lambda text: re.findall(r"^## (.+)$", text, flags=re.M)
    rec = lambda n: f"{BASE}{n:012x}/x/?k=repo"
    site = [u for text in made.values() for u in re.findall(r"\]\((https://deployedbyai\.com/[^)\s]*)\)", text)]
    cfile = company_files(hubs_, Counter(r["company"] for r in rows))
    nov4 = ["2026-11-04"]
    filed = "in The Deploy Log are filed under X."

    spec = prose("a|b [x] *y* _z_ ~w~ <t> & $5/$6 and ($2)$")
    lone = prose("a\\b `c`  one $5\n&  up")
    url = plink("a_b", "http://x.example/y_z?q=$1&r=$2")
    keys = [keyed(f"{BASE}abc/x/?k=data"), keyed(f"{BASE}abc/x/?ref=1#top"), keyed(f"{BASE}week/2026-W45/")]
    checks = [
        ("prose escapes what would redraw a cell and wraps each dollar sign when the text holds two or more",
         spec == "a\\|b \\[x\\] \\*y\\* \\_z\\_ \\~w\\~ &lt;t&gt; &amp; <span>$</span>5/<span>$</span>6 and "
                 "(<span>$</span>2)<span>$</span>", spec),
        ("prose keeps one dollar sign bare, escapes a backslash and a backtick, and closes up white space",
         lone == "a\\\\b \\`c\\` one $5 &amp; up", lone),
        ("a link's text goes through prose and its URL is untouched", url == "[a\\_b](http://x.example/y_z?q=$1&r=$2)", url),
        ("a record URL is keyed ?k=repo, in place of ?k=data, of any other query, or of none",
         keys == [f"{BASE}abc/x/?k=repo", f"{BASE}abc/x/?k=repo", f"{BASE}week/2026-W45/?k=repo"], keys),
    ]
    for name, n, dates, want in (
            ("some dated and some placed", 177, ["2025-03-03"] + ["2026-01-05"] * 122 + nov4,
             "177 rows in The Deploy Log are filed under Anthropic. 124 carry a publisher's date, from March 3, 2025 "
             "to November 4, 2026, and 53 are placed by their edition."),
            ("every row dated", 3, ["2026-11-02", "2026-11-03"] + nov4,
             f"3 rows {filed} Every one carries a publisher's date, from November 2, 2026 to November 4, 2026."),
            ("every row dated, on one day", 2, nov4 * 2,
             f"2 rows {filed} Every one carries a publisher's date, all on November 4, 2026."),
            ("one row, dated", 1, nov4,
             "1 row in The Deploy Log is filed under X. It carries a publisher's date, November 4, 2026."),
            ("no row dated", 2, [], f"2 rows {filed} Every one is placed by its edition."),
            ("one row, placed", 1, [], "1 row in The Deploy Log is filed under X. It is placed by its edition."),
            ("one dated among several", 3, nov4,
             f"3 rows {filed} 1 carries a publisher's date, November 4, 2026, and 2 are placed by their edition."),
            ("one dated and one placed", 2, nov4,
             f"2 rows {filed} 1 carries a publisher's date, November 4, 2026, and 1 is placed by its edition."),
            ("several dated on one day and one placed", 3, nov4 * 2,
             f"3 rows {filed} 2 carry a publisher's date, all on November 4, 2026, and 1 is placed by its edition.")):
        got = company_paragraph("Anthropic" if n == 177 else "X", n, dates)
        checks.append((f"a company page opens right with {name}", got == want, got))

    one_placed = ("1 row carries no publisher's date in the record and is listed in this week by the date of the "
                  "edition that carried it, which is not the day it shipped.")
    two_placed = ("2 rows carry no publisher's date in the record and are listed by the date of the edition that "
                  "carried them, which is not the day they shipped.")
    same45 = (f"The same rows are on [this week's page of the record]({BASE}week/2026-W45/?k=repo). Before it: "
              f"[October 12 to 18, 2026](2026-W42.md).")
    same42 = (f"The same rows are on [this week's page of the record]({BASE}week/2026-W42/?k=repo). After it: "
              f"[November 2 to 8, 2026](2026-W45.md).")
    gone = "1 of these rows is left out of this page for a dash in its text, and is in `data.csv` as `000000000005`."
    weeks_index = "\n".join([
        "# The Deploy Log, week by week", "",
        "Of the 3 ISO weeks that hold a row in the record, 2 have a page there, and each is listed here, newest "
        "first. The rows of the other week are in `data.csv`.", "",
        "| Week | Monday to Sunday | Rows | With a publisher's date | In the record |", "|---|---|---:|---:|---|",
        f"| [2026-W45](2026-W45.md) (in progress) | 2026-11-02 to 2026-11-08 | 5 | 4 | [page]({BASE}week/2026-W45/?k=repo) |",
        f"| [2026-W42](2026-W42.md) | 2026-10-12 to 2026-10-18 | 3 | 1 | [page]({BASE}week/2026-W42/?k=repo) |", ""])
    companies_index = "\n".join([
        "# The Deploy Log, company by company", "",
        "Of the 4 companies the record files a row under, 3 have a page there, and each is listed here, by rows, "
        "then by name. The rows of the other one are in `data.csv`.", "",
        "| Company | Rows | With a publisher's date | First | Latest | In the record |", "|---|---:|---:|---|---|---|",
        f"| [Alpha](alpha.md) | 6 | 4 | 2026-10-13 | 2026-11-04 | [page]({BASE}company/aaaaaaaaaaaa/alpha/?k=repo) |",
        f"| [Beta](same-bbbbbbbbbbbb.md) | 1 | 1 | 2026-11-04 | 2026-11-04 | [page]({BASE}company/bbbbbbbbbbbb/same/?k=repo) |",
        f"| [Gamma](same-cccccccccccc.md) | 1 | 0 | none | none | [page]({BASE}company/cccccccccccc/same/?k=repo) |", ""])
    all_weeks = index_lead(60, 60, "ISO weeks that hold a row in the record", "", "newest first", "")
    one_paged = index_lead(147, 1, "companies the record files a row under", "", "by rows, then by name", "the others")
    one_week = index_lead(1, 1, "", "ISO week that holds a row in the record", "newest first", "")
    both = pages_line("2026-W45", made)
    no_week = pages_line("2026-W44", made)
    cut = "\n".join(s for s in w45.split("\n") if "Gamma four" not in s)
    off = made["weeks/README.md"].replace("| 5 | 4 |", "| 6 | 4 |")
    lost = w45.replace("(2026-W42.md)", "(2026-W43.md)")
    checks += [
        ("placed rows read right at a count of one, in a week", placed_line(1, " in this week") == one_placed,
         placed_line(1, " in this week")),
        ("placed rows read right above one, on a company page", placed_line(2) == two_placed, placed_line(2)),
        ("a week and a company the sitemap lists get a page, a company without a row or a hub and a week without a "
         "page get none, and two companies under one last segment both carry their hub's id",
         sorted(made) == ["companies/README.md", "companies/alpha.md", "companies/same-bbbbbbbbbbbb.md",
                          "companies/same-cccccccccccc.md", "months/2026-10.md", "months/2026-11.md",
                          "months/README.md", "weeks/2026-W42.md", "weeks/2026-W45.md", "weeks/README.md"],
         sorted(made)),
        ("a week's days run newest first and its undated rows sit apart, under their edition",
         heads(w45) == ["Wednesday, November 4, 2026", "Tuesday, November 3, 2026", "Placed by their edition"],
         heads(w45)),
        ("a week with one placed row says so in the singular, over that row and its edition",
         one_placed in w45.split("\n") and f"| Edition 59, 2026-11-07 | [Gamma](../companies/same-cccccccccccc.md) "
         f"| [Gamma four]({rec(4)}) | Gamma four shipped. | [Src](http://example.com/4) |" in w45.split("\n"),
         w45.split("## Placed by their edition")[-1]),
        ("a week names the nearest earlier week that has a page here, and no later one when none has",
         same45 in w45.split("\n"), [s for s in w45.split("\n") if s.startswith("The same rows")]),
        ("the oldest week with a page names only the week after it", same42 in w42.split("\n"),
         [s for s in w42.split("\n") if s.startswith("The same rows")]),
        ("a company with a page here is linked to it, and its two dollar signs are wrapped",
         f"| [Beta](../companies/same-bbbbbbbbbbbb.md) | [Beta one]({rec(1)}) | Beta one costs <span>$</span>5/"
         f"<span>$</span>6 per 1M tokens. | [Src](http://example.com/1) |" in w45.split("\n"),
         [s for s in w45.split("\n") if "Beta one" in s]),
        ("a company with no page here is named without a link, and a record URL keyed otherwise is keyed ?k=repo",
         f"| alpha | [Small alpha]({rec(2)}) | Small alpha shipped. | [Src](http://example.com/2) |" in w45.split("\n"),
         [s for s in w45.split("\n") if "Small alpha" in s]),
        ("a row with no sentence prints its subject, and one with no source name prints its source URL",
         f"| [Alpha](../companies/alpha.md) | [Alpha three]({rec(3)}) | Alpha three | [http://example.com/3]"
         f"(http://example.com/3) |" in w45.split("\n"), [s for s in w45.split("\n") if "Alpha three" in s]),
        ("every link to deployedbyai.com on every page ends ?k=repo and none carries ?k=data",
         len(site) == 24 and all(u.endswith("?k=repo") for u in site) and not any("?k=data" in t for t in made.values()),
         [u for u in site if not u.endswith("?k=repo")] or len(site)),
        ("a row whose text carries a dash is left out and named, and its week still counts it",
         left == ["000000000005"] and w45.split("\n")[2].startswith("5 rows are listed") and gone in w45.split("\n")
         and len(table_lines(w45)) == 4 and not any(d in t for t in made.values() for d in DASHES),
         (left, w45.split("\n")[2:5], len(table_lines(w45)))),
        ("a company page counts a left out row, says so, and lists its months and its dates newest first",
         alpha.split("\n")[2] == "6 rows in The Deploy Log are filed under Alpha. 4 carry a publisher's date, from "
         "October 13, 2026 to November 4, 2026, and 2 are placed by their edition." and gone in alpha.split("\n")
         and heads(alpha) == ["November 2026", "October 2026", "Placed by their edition"]
         and [s.split(" | ")[0] for s in table_lines(alpha)] == [
             "| 2026-11-03", "| 2026-10-27", "| 2026-10-13", "| Edition 56, 2026-10-17", "| Edition 56, 2026-10-17"]
         and alpha.index("Alpha eight") < alpha.index("Alpha nine") and two_placed in alpha.split("\n")
         and f"The same rows are on [the Alpha page of the record]({BASE}company/aaaaaaaaaaaa/alpha/?k=repo)."
         in alpha.split("\n"), alpha),
        ("the week index counts each week's rows, marks the week in progress and lists newest first",
         made.get("weeks/README.md") == weeks_index, made.get("weeks/README.md")),
        ("the company index orders by rows, then by name, and prints none where no row is dated",
         made.get("companies/README.md") == companies_index, made.get("companies/README.md")),
        ("an index where every week has a page says each",
         all_weeks == "Each of the 60 ISO weeks that hold a row in the record has a page there, and each is listed "
                      "here, newest first.", all_weeks),
        ("an index with one page says 'has' and 'it'",
         one_paged == "Of the 147 companies the record files a row under, 1 has a page there, and it is listed here. "
                      "The rows of the others are in `data.csv`.", one_paged),
        ("an index of a record that holds one week reads in the singular",
         one_week == "The 1 ISO week that holds a row in the record has a page there, and it is listed here.", one_week),
        ("the README points at this week's page and the three indexes when all four were written",
         both == "Every row of this week, with its source: [weeks/2026-W45.md](weeks/2026-W45.md). The record "
                 "[week by week](weeks/README.md), [month by month](months/README.md) and [company by company]"
                 "(companies/README.md).", both),
        ("the README leaves out a week page that was not written, and the paragraph when no page was",
         no_week == "The record [week by week](weeks/README.md), [month by month](months/README.md) and [company by "
                    "company](companies/README.md)."
         and pages_line("2026-W45", {}) is None and pages_line("2026-W45", {"companies/README.md"})
         == "The record [company by company](companies/README.md).", (no_week, pages_line("2026-W45", {}))),
        ("the README's Files list names each folder only when it holds pages",
         files_lines(made) == ["- `weeks/`: one page per week the record lists, every row with its source and its "
                               "page in the record", "- `months/`: one page per month the record lists, its rows "
                               "counted by week and by company, each week linked to its page", "- `companies/`: one "
                               "page per company the record lists, the same way"] and files_lines({}) == []
         and files_lines({"months/README.md", "companies/README.md"})[1] == "- `companies/`: one page per company "
             "the record lists, every row with its source and its page in the record"
         and files_lines({"companies/README.md"}) == ["- `companies/`: one page per company the record lists, every "
                                                      "row with its source and its page in the record"],
         files_lines(made)),
        ("a company whose hub's last segment would stand in for the index carries its id",
         company_files({"ReadMe": f"{BASE}company/eeeeeeeeeeee/readme/"}, {"ReadMe": 1})
         == {"ReadMe": "readme-eeeeeeeeeeee.md"},
         company_files({"ReadMe": f"{BASE}company/eeeeeeeeeeee/readme/"}, {"ReadMe": 1})),
        ("a company hub URL of another shape stops the build before a file is named after it",
         "is not a company page" in stops(lambda: company_files({"A": f"{BASE}company/../x/"}, {"A": 1})),
         stops(lambda: company_files({"A": f"{BASE}company/../x/"}, {"A": 1}))),
        ("a page that prints one row fewer than the record holds stops the build",
         stops(lambda: reconcile({**made, "weeks/2026-W45.md": cut}, rows, cfile, today))
         == "weeks/2026-W45.md prints 3 rows and leaves out 1, the record holds 5",
         stops(lambda: reconcile({**made, "weeks/2026-W45.md": cut}, rows, cfile, today))),
        ("an index whose Rows cell is not its page's count stops the build",
         stops(lambda: reconcile({**made, "weeks/README.md": off}, rows, cfile, today))
         == "weeks/README.md and its pages disagree on the rows of 1: weeks/2026-W45.md",
         stops(lambda: reconcile({**made, "weeks/README.md": off}, rows, cfile, today))),
        ("a week index whose dated rows cell is not its week's count stops the build",
         stops(lambda: reconcile({**made, "weeks/README.md": made["weeks/README.md"].replace("| 5 | 4 |", "| 5 | 3 |")},
                                 rows, cfile, today))
         == "weeks/README.md counts 3 rows with a publisher's date for weeks/2026-W45.md, the record holds 4",
         stops(lambda: reconcile({**made, "weeks/README.md": made["weeks/README.md"].replace("| 5 | 4 |", "| 5 | 3 |")},
                                 rows, cfile, today))),
        ("a company index whose dated rows cell is not its company's count stops the build",
         stops(lambda: reconcile({**made, "companies/README.md": companies_index.replace(
             "[Alpha](alpha.md) | 6 | 4 |", "[Alpha](alpha.md) | 6 | 3 |")}, rows, cfile, today))
         == "companies/README.md counts 3 rows with a publisher's date for companies/alpha.md, the record holds 4",
         stops(lambda: reconcile({**made, "companies/README.md": companies_index.replace(
             "[Alpha](alpha.md) | 6 | 4 |", "[Alpha](alpha.md) | 6 | 3 |")}, rows, cfile, today))),
        ("a link to a page this build did not write stops the build",
         stops(lambda: reconcile({**made, "weeks/2026-W45.md": lost}, rows, cfile, today))
         == "weeks/2026-W45.md links 2026-W43.md, a page this build did not write",
         stops(lambda: reconcile({**made, "weeks/2026-W45.md": lost}, rows, cfile, today))),
        ("a dash that reaches a page stops the build",
         stops(lambda: reconcile({**made, "weeks/2026-W45.md": w45 + DASHES[0]}, rows, cfile, today))
         == "weeks/2026-W45.md would carry an em dash or an en dash",
         stops(lambda: reconcile({**made, "weeks/2026-W45.md": w45 + DASHES[0]}, rows, cfile, today))),
        ("a path outside weeks/, months/, companies/ and models/ stops the build",
         stops(lambda: reconcile({**made, "weeks/../README.md": "x"}, rows, cfile, today))
         == "weeks/../README.md is not a page under weeks/, months/, companies/ or models/",
         stops(lambda: reconcile({**made, "weeks/../README.md": "x"}, rows, cfile, today))),
    ]

    # Rows dated ahead: today is 2026-11-04 in New York, and row 12 carries 2026-11-05.
    def labelled(*pairs):
        rs = [dict(row(n, "Alpha", f"Alpha {n}", pub), lane="Tools and products", date_label=label,
                   added_at="2026-11-05T02:10:57.320Z") for n, (pub, label) in enumerate(pairs, 1)]
        return {"url": BASE, "count": len(rs), "rows": rs, "fields": list(rs[0]), "license": {"name": "CC BY 4.0"},
                "dictionary": [{"name": k, "description": "Tools and products" if k == "lane" else "x"}
                               for k in rs[0]]}

    labels = [stops(lambda: validate(labelled((pub, label)), today)) for pub, label in (
        ("2026-11-05", "Undated until its day"), ("2026-11-04", "Published Wednesday 4 Nov 2026"),
        ("2026-11-05", "Published Thursday 5 Nov 2026"), ("2026-11-04", "Undated until its day"))]
    refused = "a date_label does not match the row's date"
    # A wire row (kind backfill) that also carried an edition is filed by its publisher's date (rowDay), so the README's
    # "by the date of the edition that carried it" would be untrue of it: refused, never printed (review P3, 2026-11-29).
    both = labelled(("2026-11-04", "Published Wednesday 4 Nov 2026"))
    both["rows"][0].update(edition_n=59, edition_date="2026-11-07")
    filed_by = stops(lambda: validate(both, today))
    late_rows = [row(11, "Alpha", "Alpha come", "2026-11-03"), row(12, "Alpha", "Alpha late", "2026-11-05"),
                 row(13, "Alpha", "Alpha placed", ed=(59, "2026-11-07")), row(14, "Beta", "Beta come", "2026-11-04"),
                 row(15, "Alpha", "Alpha older", "2026-10-13")]
    lfile = company_files(hubs_, Counter(r["company"] for r in late_rows))
    try:
        late = pages(late_rows, locs, hubs_, today)[0]
        only = pages([row(21, "Beta", "Beta next", "2026-11-09")], {BASE, f"{BASE}week/2026-W46/"}, {}, today)[0]
    except SystemExit as e:
        return checks + [("the pages build from rows dated ahead and reconcile", False, str(e.code))]
    l45, lalpha, w46 = late["weeks/2026-W45.md"], late["companies/alpha.md"], only["weeks/2026-W46.md"]
    # 2026-11-28: edition 62 carried Inkling 2 Mini on Ollama, published 2026-11-21 (W47), and the record's own week of
    # 23 November lists it (rowDay). Filed by its publisher's date here, it sat one week early: weeks/2026-W47.md held
    # 487 rows under "The same rows are on this week's page of the record", which held 486.
    carried_rows = [row(31, "Alpha", "Alpha wire", "2026-11-03"),
                    row(32, "Beta", "Beta carried", "2026-10-28", ed=(59, "2026-11-07"))]
    try:
        carried = pages(carried_rows, {BASE, f"{BASE}week/2026-W44/", f"{BASE}week/2026-W45/"}, hubs_,
                        datetime.date(2026, 11, 8))[0]
    except SystemExit as e:
        return checks + [("the pages build from a row an edition carried from an earlier week", False, str(e.code))]
    c45 = carried.get("weeks/2026-W45.md", "")
    one_ahead = ("1 row carries a publisher's date that has not yet come in New York. The record prints no date for "
                 "it until that day, and neither does this page.")
    unprinted = lambda text: "2026-11-05" not in text and "November 5, 2026" not in text
    guard = [stops(lambda: reconcile({**late, path: text}, late_rows, lfile, today)) for path, text in (
        ("weeks/2026-W45.md", l45.replace("## Undated until its day", "## Thursday, November 5, 2026")),
        ("companies/alpha.md", lalpha.replace("| [Alpha late]", "| 2026-11-05 | [Alpha late]")),
        ("companies/README.md", late["companies/README.md"].replace("| 2026-11-03 |", "| 2026-11-05 |")),
        ("companies/alpha.md", lalpha.replace("to November 3, 2026,", "to November 5, 2026,")))]
    checks += [
        ("a row dated ahead must read 'Undated until its day', a row whose day has come must read 'Published', and "
         "either the other way stops the build", labels == ["did not stop", "did not stop", refused, refused], labels),
        ("a week lists a row dated ahead under no day, in its own section, and still counts it in its opening",
         heads(l45) == ["Wednesday, November 4, 2026", "Tuesday, November 3, 2026", "Undated until its day",
                        "Placed by their edition"] and unprinted(l45) and one_ahead in l45.split("\n")
         and f"| [Alpha](../companies/alpha.md) | [Alpha late]({rec(12)}) | Alpha late shipped. | [Src]"
             f"(http://example.com/12) |" in l45.split("\n")
         and l45.split("\n")[2].startswith("4 rows are listed for November 2 to 8, 2026 in The Deploy Log, from 2 "
                                           "companies. Alpha shipped the most, 3 rows, then Beta with 1. 3 carry a "
                                           "publisher's date and 1 is placed by their edition."),
         (heads(l45), l45.split("\n")[2])),
        ("a company page lists a row dated ahead under no month, and its range ends on a day that has come",
         heads(lalpha) == ["November 2026", "October 2026", "Undated until its day", "Placed by their edition"]
         and unprinted(lalpha) and one_ahead in lalpha.split("\n")
         and f"| [Alpha late]({rec(12)}) | Alpha late shipped. | [Src](http://example.com/12) |" in lalpha.split("\n")
         and lalpha.split("\n")[2] == "4 rows in The Deploy Log are filed under Alpha. 3 carry a publisher's date, "
         "from October 13, 2026 to November 3, 2026, and 1 is placed by its edition. 1 of those dates has not yet "
         "come in New York.", (heads(lalpha), lalpha.split("\n")[2])),
        ("the indexes count a row dated ahead as dated, and First and Latest are days that have come",
         f"| [Alpha](alpha.md) | 4 | 3 | 2026-10-13 | 2026-11-03 | [page]({BASE}company/aaaaaaaaaaaa/alpha/?k=repo) |"
         in late["companies/README.md"].split("\n")
         and f"| [2026-W45](2026-W45.md) (in progress) | 2026-11-02 to 2026-11-08 | 4 | 3 | [page]({BASE}week/"
             f"2026-W45/?k=repo) |" in late["weeks/README.md"].split("\n"),
         [s for s in late["companies/README.md"].split("\n") if s.startswith("| [Alpha]")]),
        ("a row an edition carried is filed in its edition's week, as the record's week page files it (rowDay), "
         "under no day heading of another week, beside its edition and its publisher's date",
         "weeks/2026-W44.md" not in carried and heads(c45) == ["Tuesday, November 3, 2026", "Published in another week"]
         and "1 row carries a publisher's date in another week and is listed in this week by the date of the edition "
             "that carried it." in c45.split("\n")
         and any(s.startswith("| Edition 59, 2026-11-07 | 2026-10-28 | [Beta](../companies/") and "[Beta carried]("
                 f"{rec(32)})" in s for s in c45.split("\n"))
         and c45.split("\n")[2].startswith("2 rows are listed for November 2 to 8, 2026 in The Deploy Log, from 2 "
                                            "companies.")
         and f"| [2026-W45](2026-W45.md) (in progress) | 2026-11-02 to 2026-11-08 | 2 | 2 | [page]({BASE}week/"
             f"2026-W45/?k=repo) |" in carried.get("weeks/README.md", "").split("\n"),
         (sorted(carried), heads(c45), c45.split("\n")[2:3])),
        ("a row filed by a day other than its edition's, else its publisher's, stops the build: the README names that "
         "rule", filed_by == "a row is filed by a day other than the README's rule names: its edition's date, else its "
         "publisher's", filed_by),
        ("a row with no kind stops the build: the day the record files it under cannot be read without it",
         stops(lambda: row_day({"row_key": "x", "published_date": "2026-11-03", "edition_date": None}))
         == "row x carries no kind, so the day the record files it under cannot be read",
         "did not stop"),
        ("a week whose only row is dated ahead still gets its page, with no day heading",
         heads(w46) == ["Undated until its day"] and one_ahead in w46.split("\n")
         and w46.split("\n")[2] == "1 row is listed for November 9 to 15, 2026 in The Deploy Log, from 1 company. "
         "Beta shipped it. 1 carries a publisher's date and 0 are placed by their edition.",
         (heads(w46), w46.split("\n")[2])),
        ("rows dated ahead read right above one, on a page",
         ahead_line(6, True) == "6 rows carry a publisher's date that has not yet come in New York. The record "
                                "prints no date for them until that day, and neither does this page.",
         ahead_line(6, True)),
        ("the README says how many rows are dated ahead, in the singular, above one, and not at all when none is",
         [ahead_line(1), ahead_line(6), ahead_line(0)] == [
             "1 row carries a publisher's date that has not yet come in New York, and is listed from that day.",
             "6 rows carry a publisher's date that has not yet come in New York, and are listed from that day.", ""],
         [ahead_line(1), ahead_line(6), ahead_line(0)]),
        ("a day heading, a Date cell, an index cell or a company's range that prints a day that has not come stops "
         "the build", guard == [
             f"{path} prints 2026-11-05, a publisher's date that has not yet come in New York"
             for path in ("weeks/2026-W45.md", "companies/alpha.md", "companies/README.md", "companies/alpha.md")],
         guard),
    ]
    for name, n, dates, late_n, want in (
            ("every date ahead and some rows placed", 7, [], 2,
             f"7 rows {filed} 2 carry a publisher's date and 5 are placed by their edition. 2 of those dates have "
             f"not yet come in New York."),
            ("every row dated and every date ahead", 2, [], 2,
             f"2 rows {filed} Every one carries a publisher's date. 2 of those dates have not yet come in New York."),
            ("one row, dated ahead", 1, [], 1,
             "1 row in The Deploy Log is filed under X. It carries a publisher's date, which has not yet come in "
             "New York."),
            ("one date, ahead, among placed rows", 3, [], 1,
             f"3 rows {filed} 1 carries a publisher's date and 2 are placed by their edition. That date has not "
             f"yet come in New York."),
            ("one day that has come and two ahead", 3, nov4, 2,
             f"3 rows {filed} Every one carries a publisher's date, 1 on November 4, 2026. 2 of those dates have "
             f"not yet come in New York."),
            ("a range that has come and three dates ahead", 9, ["2026-11-02"] + nov4, 3,
             f"9 rows {filed} 5 carry a publisher's date, from November 2, 2026 to November 4, 2026, and 4 are "
             f"placed by their edition. 3 of those dates have not yet come in New York.")):
        got = company_paragraph("X", n, dates, late_n)
        checks.append((f"a company page opens right with {name}", got == want, got))

    # Review round 1: the README's example row, names in a week's opening, and a link's destination.
    served = {n: ({"Content-Type": m, "Access-Control-Allow-Origin": CORS}, f"https://example.com/{n}")
              for n, m in MEDIA.items()}
    came, undated = ("2026-11-04", "Published Wednesday 4 Nov 2026"), ("2026-11-05", "Undated until its day")
    built = "as `data.json` served it when this file was built on November 4, 2026 (ET):"

    def example(*pairs):
        d = labelled(*pairs)
        try:
            text = "\n".join(api(d, served, True, today))
        except SystemExit as e:
            return str(e.code)
        return ([s.strip() for s in text.split("\n") if s.startswith("Example: ") or '"published_date"' in s],
                stops(lambda: check_ahead(text, d["rows"], today, "README")))

    two = labelled(undated, came)["rows"]
    no_day = "README prints 2026-11-05, a publisher's date that has not yet come in New York"
    old_readme = [stops(lambda: check_ahead(text, two, today, "README")) for text in (
        json.dumps(two[0], indent=2), "Rows are listed from September 17, 2025 to November 5, 2026, each",
        "| OpenAI | 273 | 166 | 2025-09-25 | 2026-11-05 |", '  "added_at": "2026-11-05T02:10:57.320Z",')]
    # A Saturday evening, with a row dated the Sunday its week runs to: the week's sentence names that Sunday.
    sat, sunday_row = datetime.date(2026, 11, 7), ("2026-11-08", "Undated until its day")
    weekend = labelled(sunday_row, ("2026-11-07", "Published Saturday 7 Nov 2026"))
    saturday = "\n".join([week_paragraph(2, 2, Counter({"Alpha": 2}), datetime.date(2026, 11, 2),
                                         datetime.date(2026, 11, 8), sat),
                          "Rows are listed from November 2, 2026 to November 7, 2026, each by its publisher's date",
                          *api(weekend, served, True, sat)])
    en = DASHES[1]
    try:
        named = pages([row(31, f"Del{en}ta", "Delta one", "2026-11-04"), row(32, f"Del{en}ta", "Delta two", "2026-11-03"),
                       row(33, "Alpha", "Alpha one", "2026-11-04")], locs, hubs_, today)
    except SystemExit as e:
        named = ({}, str(e.code))
    try:
        odd = pages([row(34, "A_B*", "Odd one", "2026-11-04")], locs, {}, today)[0]["weeks/2026-W45.md"]
    except SystemExit as e:
        odd = str(e.code)
    n45, third = named[0].get("weeks/2026-W45.md", ""), lambda text: (text.split("\n") + ["", "", ""])[2]
    checks += [
        ("the README's example is the first object in rows, in the same words, when its day has come",
         example(came, undated) == ([f"Example: the first object in `rows`, {built}", '"published_date": "2026-11-04",'],
                                    "did not stop"), example(came, undated)),
        ("the README's example passes over a row dated ahead, says so, and prints no day that has not come",
         example(undated, came) == ([f"Example: the first object in `rows` whose publisher's date has come in New "
                                     f"York, {built}", '"published_date": "2026-11-04",'], "did not stop"),
         example(undated, came)),
        ("a record whose every row is dated ahead has no example to print, and stops the build",
         example(undated) == "every row in data.json carries a publisher's date that has not yet come in New York",
         example(undated)),
        ("a README that prints a day that has not come stops the build, in the data's words, in prose or in a cell, "
         "and a UTC stamp on that day does not", old_readme == [no_day, no_day, no_day, "did not stop"], old_readme),
        ("a README built on a Saturday with a row dated that week's Sunday passes, while its week names that Sunday",
         "The week runs to Sunday, November 8, 2026, and was still in progress" in saturday
         and '"published_date": "2026-11-07"' in saturday
         and stops(lambda: check_ahead(saturday, weekend["rows"], sat, "README")) == "did not stop",
         stops(lambda: check_ahead(saturday, weekend["rows"], sat, "README"))),
        ("a week whose top company's name carries a dash builds, counts the rows it can name, and names the rest",
         named[1] == ["00000000001f", "000000000020"] and n45 != "" and not any(d in t for t in named[0].values() for d in DASHES)
         and third(n45).startswith("1 row is listed for November 2 to 8, 2026 in The Deploy Log, from 1 "
                                   "company. Alpha shipped it. 1 carries a publisher's date")
         and "2 more rows count in this week but are left out of this page for a dash in their company's name, "
             "and are in `data.csv` as `00000000001f` and `000000000020`." in n45.split("\n")
         and left_line(["00000000001f"], more=True) == "1 more row counts in this week but is left out of this page "
             "for a dash in its company's name, and is in `data.csv` as `00000000001f`."
         and len(table_lines(n45)) == 1 and "| 3 | 3 |" in named[0].get("weeks/README.md", ""),
         (named[1], n45.split("\n")[2:5])),
        ("a company's name in a week's opening goes through prose",
         third(odd).startswith("1 row is listed for November 2 to 8, 2026 in The Deploy Log, from 1 company. "
                               "A\\_B\\* shipped it."), third(odd) or odd),
        ("a link's destination has its pipe, space, brackets and backslash percent encoded, and nothing else",
         [dest("http://e.example/a|b (c)<d>\\e?q=$1&r=_2"), plink("x", "http://e.example/a|b(c)")]
         == ["http://e.example/a%7Cb%20%28c%29%3Cd%3E%5Ce?q=$1&r=_2", "[x](http://e.example/a%7Cb%28c%29)"],
         [dest("http://e.example/a|b (c)<d>\\e?q=$1&r=_2"), plink("x", "http://e.example/a|b(c)")]),
    ]

    with tempfile.TemporaryDirectory() as root:
        for path in ("weeks/old.md", "weeks/keep.txt", "companies/gone.md", "models/gone.md", "other/old.md",
                     "notes.md"):
            os.makedirs(os.path.dirname(os.path.join(root, path)), exist_ok=True)
            with open(os.path.join(root, path), "w") as f:
                f.write("stale\n")
        write_pages({p: made[p] for p in ("weeks/2026-W45.md", "companies/alpha.md")}, root)
        have = sorted(os.path.relpath(os.path.join(at, name), root).replace(os.sep, "/")
                      for at, _, names in os.walk(root) for name in names)
        with open(os.path.join(root, "weeks", "2026-W45.md"), encoding="utf-8") as f:
            wrote = f.read() == w45
    checks.append(("writing the pages removes a stale .md in the three folders and nothing else",
                   wrote and have == ["companies/alpha.md", "notes.md", "other/old.md", "weeks/2026-W45.md",
                                      "weeks/keep.txt"], have))
    with tempfile.TemporaryDirectory() as root:
        write_pages({}, root)
        checks.append(("a build with no page still leaves the four folders, which the workflow stages by name",
                       sorted(os.listdir(root)) == ["companies", "models", "months", "weeks"],
                       sorted(os.listdir(root))))
    return checks + selftest_months(row, stops, made) + selftest_models(row, stops, hubs_, locs, today)


def selftest_months(row, stops, made):
    """The pages under months/, from rows made here, no network. October 2026 holds 12 rows: one on Wednesday 1
    October in a week that began in September, one an edition placed, and one under a company whose name carries a
    dash; its week 42 has no page here. The sitemap lists the record's pages for October and for September, which holds
    1 row, under the record's bar of 10, so only October's is linked. made is the first fixture's pages: its November
    is the month in progress, and its October has a week with no page."""
    en = DASHES[1]
    rows = [row(1, "Alpha", "A1", "2026-09-30"), row(2, "Alpha", "A2", "2026-10-01"),
            row(3, "Beta", "B3", "2026-10-02"), *[row(n, "Beta", f"B{n}", "2026-10-05") for n in (4, 5, 6)],
            row(7, "Gamma", "G7", "2026-10-06"), row(8, "Gamma", "G8", "2026-10-07"),
            row(9, "Delta", "D9", "2026-10-08"), row(10, "Alpha", "A10", "2026-10-12"),
            row(11, "Alpha", "A11", "2026-10-13"), row(12, "Gamma", "G12", ed=(56, "2026-10-17")),
            row(13, f"Ze{en}ta", "Z13", "2026-10-14"), row(14, "Beta", "B14", "2026-11-02")]
    hubs_ = {"Alpha": f"{BASE}company/aaaaaaaaaaaa/alpha/", "Beta": f"{BASE}company/bbbbbbbbbbbb/beta/",
             "Gamma": f"{BASE}company/cccccccccccc/gamma/"}
    locs = {BASE, f"{BASE}week/2026-W40/", f"{BASE}week/2026-W41/", f"{BASE}month/2026-10/",
            f"{BASE}month/2026-09/"} | set(hubs_.values())
    today = datetime.date(2026, 12, 15)
    try:
        got = pages(rows, locs, hubs_, today)[0]
    except SystemExit as e:
        return [("the month pages build from the rows made here and reconcile", False, str(e.code))]
    cfile = company_files(hubs_, Counter(r["company"] for r in rows))
    october = "\n".join([
        "# What shipped in AI, October 2026", "",
        "11 rows are listed for October 2026 in The Deploy Log, from 4 companies. Beta shipped the most, 4 rows, then "
        "Alpha and Gamma with 3 each. 10 carry a publisher's date and 1 is placed by their edition.", "",
        "1 more row is counted in the weeks below but not in this opening or the companies below, for a dash in its "
        "company's name, and is in `data.csv` as `00000000000d`.", "",
        f"The same rows are on [this month's page of the record]({BASE}month/2026-10/?k=repo). Before it: "
        "[September 2026](2026-09.md). After it: [November 2026](2026-11.md).", "",
        "## Weeks", "",
        "A week that runs into another month is counted here by its rows filed in this month.", "",
        "| Week | Monday to Sunday | Rows in this month |", "|---|---|---:|",
        "| 2026-W42 | 2026-10-12 to 2026-10-18 | 4 |",
        "| [2026-W41](../weeks/2026-W41.md) | 2026-10-05 to 2026-10-11 | 6 |",
        "| [2026-W40](../weeks/2026-W40.md) | 2026-09-28 to 2026-10-04 | 2 |", "",
        "## Companies", "", "Ordered by rows in this month, then by name.", "",
        "| Company | Rows in this month |", "|---|---:|",
        "| [Beta](../companies/beta.md) | 4 |", "| [Alpha](../companies/alpha.md) | 3 |",
        "| [Gamma](../companies/gamma.md) | 3 |", "| Delta | 1 |", "",
        "Every row of this month in a week linked above, with its source, is listed on that week's page. A week named "
        "without a link has no page here, and its rows are in `data.csv`.", ""])
    index = "\n".join([
        "# The Deploy Log, month by month", "",
        "Each of the 3 calendar months that hold a row in the record has a page here, newest first.", "",
        "| Month | Rows | Companies |", "|---|---:|---:|",
        "| [2026-11](2026-11.md) | 1 | 1 |", "| [2026-10](2026-10.md) | 12 | 4 |", "| [2026-09](2026-09.md) | 1 | 1 |",
        ""])
    sept, nov = got.get("months/2026-09.md", ""), made.get("months/2026-11.md", "")
    redo = lambda path, text: stops(lambda: reconcile({**got, path: text}, rows, cfile, today))
    firms = re.search(r"^\| \[2026-10\]\(2026-10\.md\) \| [\d,]+ \| ([\d,]+) \|$", got.get("months/README.md", ""),
                      re.M)
    listed = len(table_lines(got.get("months/2026-10.md", "").partition("\n## Companies\n")[2]))
    swapped_weeks = october.replace("| 6 |", "| 7 |").replace("2026-10-04 | 2 |", "2026-10-04 | 1 |")
    swapped_firms = october.replace("(../companies/beta.md) | 4 |", "(../companies/beta.md) | 3 |").replace(
        "| Delta | 1 |", "| Delta | 2 |")
    return [
        ("a month page counts its rows by week and by company, links each week page and each company page here, "
         "names a week with no page and a company with none in plain text, and links the record's month page at 10 "
         "rows or more", got.get("months/2026-10.md") == october, got.get("months/2026-10.md")),
        ("the month index counts each month's rows and companies, newest first", got.get("months/README.md") == index,
         got.get("months/README.md")),
        ("a month under the record's bar of 10 rows links no page of the record, though the sitemap lists it",
         sept.split("\n")[4] == "After it: [October 2026](2026-10.md)." and f"{BASE}month/" not in sept,
         sept.split("\n")[4:5]),
        ("a month in progress says so, and a page whose rows are all on linked weeks says every row is there, or named",
         nov.split("\n")[2].endswith("The month runs to November 30, 2026, and was still in progress when this file "
                                     "was built on November 4, 2026 (ET).")
         and nov.split("\n")[-2] == "Every row of this month, with its source, is listed on the week pages linked "
                                    "above, or named there where it is left out."
         and "(in progress)" in made.get("months/README.md", ""), nov),
        ("a month page whose weeks do not sum to the month's rows stops the build",
         redo("months/2026-10.md", october.replace("| 6 |", "| 7 |"))
         == "months/2026-10.md counts 4, 7, 2 rows by week, the record holds 12",
         redo("months/2026-10.md", october.replace("| 6 |", "| 7 |"))),
        ("a month page whose companies do not sum to the month's rows, with the row it leaves out, stops the build",
         redo("months/2026-10.md", october.replace("| Delta | 1 |\n", ""))
         == "months/2026-10.md counts 4, 3, 3 rows by company and leaves out 1, the record holds 12",
         redo("months/2026-10.md", october.replace("| Delta | 1 |\n", ""))),
        ("a month index whose Rows cell is not its month's count stops the build",
         redo("months/README.md", index.replace("| 12 | 4 |", "| 11 | 4 |"))
         == "months/README.md and its pages disagree on the rows of 1: months/2026-10.md",
         redo("months/README.md", index.replace("| 12 | 4 |", "| 11 | 4 |"))),
        ("the month index counts a month's companies as its page lists them, leaving out a company whose name carries "
         "a dash", firms is not None and firms.group(1) == str(listed) == "4"
         and "from 4 companies" in got.get("months/2026-10.md", "").split("\n")[2], (firms and firms.group(0), listed)),
        ("a month page whose weeks sum to the month's rows but miscount one stops the build",
         redo("months/2026-10.md", swapped_weeks) == "months/2026-10.md counts 7 rows in 2026-W41, the record holds 6",
         redo("months/2026-10.md", swapped_weeks)),
        ("a month page whose companies sum to the month's rows but miscount one stops the build",
         redo("months/2026-10.md", swapped_firms) == "months/2026-10.md counts 3 rows for Beta, the record holds 4",
         redo("months/2026-10.md", swapped_firms)),
        ("a month page whose opening miscounts its companies stops the build",
         redo("months/2026-10.md", october.replace("from 4 companies", "from 5 companies"))
         == "months/2026-10.md opens with 11 rows from 5 companies, the record holds 11 from 4",
         redo("months/2026-10.md", october.replace("from 4 companies", "from 5 companies"))),
        ("a month index whose Companies cell is not its month's count stops the build",
         redo("months/README.md", index.replace("| 12 | 4 |", "| 12 | 5 |"))
         == "months/README.md counts 5 companies for months/2026-10.md, the record holds 4",
         redo("months/README.md", index.replace("| 12 | 4 |", "| 12 | 5 |"))),
    ]


def selftest_models(row, stops, hubs_, locs, today):
    """The pages under models/, from rows made here, no network: which models get a page, the opening, the table of
    companies and its First listed rule, the rows below it, the index, and each sum reconcile reads back. Today is
    2026-11-04 in New York. Kimi K3 is named by 6 rows from 4 companies: RunPod on a day that has come and in a row
    whose text carries a dash, Amazon Web Services in an edition (Saturday 2026-09-19) and on a later publisher's date,
    Vercel in an edition only, Zeta on a day that has not come. Gamma 2 is named by 2 rows; a model listed with a dash
    in its name, one listed with no row and one with rows but no listed page get no page."""
    m = lambda n, ids, **kw: dict(row(n, kw.pop("company"), kw.pop("subject"), **kw), models=ids)
    k, g, d, z, solo = "aaaaaaaaaaab", "aaaaaaaaaaac", "aaaaaaaaaaad", "aaaaaaaaaaae", "aaaaaaaaaaaf"
    rows = [m(41, [k], company="RunPod", subject="Kimi K3 on 8xB300 Pod", pub="2026-11-03"),
            m(42, [k], company="Amazon Web Services", subject="Kimi K3 on Bedrock", ed=(52, "2026-09-19")),
            m(43, [k], company="Vercel", subject="Kimi K3", ed=(43, "2026-07-18")),
            m(44, [k, g], company="Amazon Web Services", subject="Kimi K3 and Gamma 2 in Bedrock", pub="2026-10-27"),
            m(45, [k], company="Zeta", subject="Kimi K3 on Zeta", pub="2026-11-05"),
            m(46, [k], company="RunPod", subject=f"Kimi K3 {DASHES[0]} pods", pub="2026-11-04"),
            m(47, [g], company="Alpha", subject="Gamma 2 in Alpha", pub="2026-11-04"),
            m(48, [d], company="Beta", subject="Delta one", pub="2026-11-04"),
            m(49, [solo], company="Beta", subject="Solo one", pub="2026-11-04")]
    hubs_ = dict(hubs_, **{"Amazon Web Services": f"{BASE}company/abababababab/amazon-web-services/"})
    models = {k: ("Kimi K3", f"{BASE}model/{k}/kimi-k3/"), g: ("Gamma 2", f"{BASE}model/{g}/gamma-2/"),
              d: (f"Del{DASHES[1]}ta", f"{BASE}model/{d}/delta/"), z: ("Zed 1", f"{BASE}model/{z}/zed-1/")}
    locs = locs | set(hubs_.values()) | {u for _, u in models.values()}
    try:
        made, left = pages(rows, locs, hubs_, today, models)
    except SystemExit as e:
        return [("the model pages build from the rows made here and reconcile", False, str(e.code))]
    if not {"models/kimi-k3.md", "models/gamma-2.md", "models/README.md"} <= set(made):
        return [("the model pages and their index are written", False, sorted(made))]
    kimi, index = made["models/kimi-k3.md"], made["models/README.md"]
    lines = kimi.split("\n")
    heads = re.findall(r"^## (.+)$", kimi, flags=re.M)
    rec = lambda n: f"{BASE}{n:012x}/x/?k=repo"
    src = lambda n: f"[Src](http://example.com/{n})"
    aws = "[Amazon Web Services](../companies/amazon-web-services.md)"
    available = [
        "| Company | First listed | Rows |", "|---|---|---:|",
        f"| {aws} | 2026-10-27 | 2 |", "| RunPod | 2026-11-03 | 1 |", "| Vercel | Edition 43, 2026-07-18 | 1 |",
        "| Zeta | Undated until its day | 1 |"]
    models_index = "\n".join([
        "# The Deploy Log, model by model", "",
        "Of the 4 models the record's rows name, 2 have a page there, and each is listed here, by companies, then by "
        "rows, then by name. The rows of the others are in `data.csv`.", "",
        f"The record lists its model pages on [its model index]({BASE}model/?k=repo).", "",
        "| Model | Rows | Companies | In the record |", "|---|---:|---:|---|",
        f"| [Kimi K3](kimi-k3.md) | 6 | 4 | [page]({BASE}model/{k}/kimi-k3/?k=repo) |",
        f"| [Gamma 2](gamma-2.md) | 2 | 2 | [page]({BASE}model/{g}/gamma-2/?k=repo) |", ""])
    mfile = {k: "kimi-k3.md", g: "gamma-2.md"}
    cfile = company_files(hubs_, Counter(r["company"] for r in rows))
    redo = lambda path, text: stops(lambda: reconcile({**made, path: text}, rows, cfile, today, mfile))
    site = [u for text in made.values() for u in re.findall(r"\]\((https://deployedbyai\.com/[^)\s]*)\)", text)
            if "/model/" in u or text in (kimi, index)]
    swapped = kimi.replace(f"| {aws} | 2026-10-27 | 2 |", f"| {aws} | 2026-10-27 | 1 |").replace(
        "| RunPod | 2026-11-03 | 1 |", "| RunPod | 2026-11-03 | 2 |")
    return [
        ("a model index whose Companies cell is not its model's count stops the build",
         redo("models/README.md", models_index.replace("| 6 | 4 |", "| 6 | 3 |"))
         == "models/README.md counts 3 companies for models/kimi-k3.md, the record holds 4",
         redo("models/README.md", models_index.replace("| 6 | 4 |", "| 6 | 3 |"))),
        ("a model page whose companies sum to its printed rows but miscount one stops the build",
         redo("models/kimi-k3.md", swapped) == "models/kimi-k3.md counts 1 rows for Amazon Web Services, the record "
         "holds 2", redo("models/kimi-k3.md", swapped)),
        ("a model the record lists gets a page named by its URL, and one listed with a dash in its name, one listed "
         "with no row and one whose rows name it with no page listed get none",
         sorted(p for p in made if p.startswith("models/")) == ["models/README.md", "models/gamma-2.md",
                                                                 "models/kimi-k3.md"],
         sorted(p for p in made if p.startswith("models/"))),
        ("a model page is headed by the model's name, opens with its rows, companies and days that have come, says "
         "which row it leaves out, and links its page of the record keyed ?k=repo",
         lines[:7] == ["# Kimi K3", "",
                       "6 rows in The Deploy Log from 4 companies name Kimi K3. 4 carry a publisher's date, from "
                       "October 27, 2026 to November 4, 2026, and 2 are placed by their edition. 1 of those dates has "
                       "not yet come in New York.", "",
                       "1 of these rows is left out of this page for a dash in its text, and is in `data.csv` as "
                       "`00000000002e`.", "",
                       f"The same rows are on [the Kimi K3 page of the record]({BASE}model/{k}/kimi-k3/?k=repo)."],
         lines[:7]),
        ("the table of companies is headed by what it measures, says why a company is in it, lists each by its "
         "earliest publisher's date that has come, a publisher's date before an earlier edition, an edition where it "
         "has no date, the record's words where its date is ahead, and counts the rows it prints",
         "\n".join(available) in kimi and heads[0] == "Companies with rows naming it" and "available" not in heads[0]
         and "A company is listed when one of its rows names the model, and each row says what shipped. First listed "
             "is the earliest publisher's date among the company's rows here that has come in New York; "
             "a company whose rows carry none is listed by the earliest edition that carried one, which is not the "
             "day it shipped; a company whose only dates have not yet come reads Undated until its day." in lines,
         kimi.split(f"## {NAMING}")[-1].split("\n## ")[0]),
        ("the rule over the table names only the clauses a company is listed by",
         available_line([("A", "2026-11-03", 1)]) == "A company is listed when one of its rows names the model, and "
         "each row says what shipped. First listed is the earliest publisher's date among the company's rows here "
         "that has come in New York.", available_line([("A", "2026-11-03", 1)])),
        ("a model page's rows run newest first under their months, then undated until their day, then placed by "
         "their edition, each with its company and its source",
         heads == [NAMING, "November 2026", "October 2026", "Undated until its day", "Placed by their edition"]
         and f"| 2026-11-03 | RunPod | [Kimi K3 on 8xB300 Pod]({rec(41)}) | Kimi K3 on 8xB300 Pod shipped. | "
             f"{src(41)} |" in lines
         and f"| 2026-10-27 | {aws} | [Kimi K3 and Gamma 2 in Bedrock]({rec(44)}) | Kimi K3 and Gamma 2 in Bedrock "
             f"shipped. | {src(44)} |" in lines
         and f"| Zeta | [Kimi K3 on Zeta]({rec(45)}) | Kimi K3 on Zeta shipped. | {src(45)} |" in lines
         and "2026-11-05" not in kimi and "November 5, 2026" not in kimi
         and kimi.index("Edition 52, 2026-09-19 | " + aws) < kimi.index("Edition 43, 2026-07-18 | Vercel")
         and placed_line(2) in lines and len(table_lines(kimi)) == 5 + 4, heads),
        ("the model index counts each model's rows and companies, links the record's model index, and orders by "
         "companies, then rows, then name", index == models_index, index),
        ("every link to deployedbyai.com on a model page and the model index ends ?k=repo",
         site and all(u.endswith("?k=repo") for u in site), site),
        ("the README names the model index beside the other two, and its Files list the folder",
         pages_line("2026-W45", {"weeks/README.md", "companies/README.md", "models/README.md"})
         == "The record [week by week](weeks/README.md), [company by company](companies/README.md) and [model by "
            "model](models/README.md)."
         and files_lines({"weeks/README.md", "companies/README.md", "models/README.md"})[-1]
         == "- `models/`: one page per model the record lists, the same way"
         and files_lines({"models/README.md"}) == ["- `models/`: one page per model the record lists, every row with "
                                                   "its source and its page in the record"],
         pages_line("2026-W45", {"weeks/README.md", "companies/README.md", "models/README.md"})),
        ("a model page that drops a row below its table of companies stops the build",
         redo("models/kimi-k3.md", "\n".join(s for s in lines if "Kimi K3 on Zeta" not in s or "First" in s))
         == "models/kimi-k3.md counts 2, 1, 1, 1 rows by company and prints 4",
         redo("models/kimi-k3.md", "\n".join(s for s in lines if "Kimi K3 on Zeta" not in s or "First" in s))),
        ("a model page whose table of companies is gone stops the build",
         redo("models/kimi-k3.md", kimi.replace(f"## {NAMING}", "## Elsewhere"))
         == "models/kimi-k3.md counts no rows by company and prints 9",
         redo("models/kimi-k3.md", kimi.replace(f"## {NAMING}", "## Elsewhere"))),
        ("a model index whose Rows cell is not its page's count stops the build",
         redo("models/README.md", index.replace("| 6 | 4 |", "| 7 | 4 |"))
         == "models/README.md and its pages disagree on the rows of 1: models/kimi-k3.md",
         redo("models/README.md", index.replace("| 6 | 4 |", "| 7 | 4 |"))),
        ("a model page that prints a day that has not come, in its table of companies or its opening, stops the build",
         [redo("models/kimi-k3.md", kimi.replace("| Zeta | Undated until its day |", "| Zeta | 2026-11-05 |")),
          redo("models/kimi-k3.md", kimi.replace("to November 4, 2026,", "to November 5, 2026,"))]
         == ["models/kimi-k3.md prints 2026-11-05, a publisher's date that has not yet come in New York"] * 2,
         [redo("models/kimi-k3.md", kimi.replace("| Zeta | Undated until its day |", "| Zeta | 2026-11-05 |")),
          redo("models/kimi-k3.md", kimi.replace("to November 4, 2026,", "to November 5, 2026,"))]),
        ("a dash that reaches a model page stops the build",
         redo("models/gamma-2.md", made["models/gamma-2.md"] + DASHES[1])
         == "models/gamma-2.md would carry an em dash or an en dash",
         redo("models/gamma-2.md", made["models/gamma-2.md"] + DASHES[1])),
        ("a model page URL of another shape stops the build before a file is named after it",
         "is not a model page" in stops(lambda: pages(rows, locs, hubs_, today, {k: ("Kimi K3", f"{BASE}model/x/")})),
         stops(lambda: pages(rows, locs, hubs_, today, {k: ("Kimi K3", f"{BASE}model/x/")}))),
        ("the rows left out of the model pages are the ones whose text carries a dash", left == ["00000000002e"], left),
    ]


def selftest_ways():
    """other_ways() against a site made here, no network: a surface that answers 200 with its media type and a body
    holding what its line says gets its line, and one that answers 404, another status, another media type, nothing,
    a body cut short, or a body missing what its line says gets none, is named on stderr, and leaves every other line
    as it was."""
    import contextlib
    site = re.match(r"https://[^/]+/", BASE).group(0)
    src = "&lt;p&gt;SOURCE &lt;a href=&quot;https://example.com/&quot;&gt;Example&lt;/a&gt;&lt;/p&gt;"
    rss = lambda *descs: ("<rss><channel>" + "".join(f"<item><title>t</title><description>{d}</description></item>"
                                                    for d in descs) + "</channel></rss>").encode()
    feed = lambda *urls: json.dumps({"items": [{"id": str(n), **({"external_url": u} if u else {})}
                                               for n, u in enumerate(urls)]}).encode()
    paths = ["/log/data.json", "/log/data.csv", "/log/feed.json", "/log/feed.xml", "/log/status.json"]
    api_doc = lambda ps, version="3.1.0": json.dumps({"openapi": version, "paths": {p: {} for p in ps}}).encode()
    md_line = f"- Markdown: pages answer in Markdown, for example [x]({BASE}index.md)\n"
    llms = lambda head="# deployedbyai", feeds=True, md=True, front=True: (
        f"{head}\n\n" + (f"- [The Deploy Log]({BASE}): every row\n" if front else "")
        + f"- [Data, CSV]({BASE}data.csv)\n" + (f"- [Feed, RSS]({BASE}feed.xml)\n" if feeds else "")
        + (md_line if md else "")).encode()
    llms_full = lambda head="# deployedbyai", mcp=True, row=True: (
        f"# deployedbyai: in one file\n\n{head}\n\n" + (f"- [MCP server]({BASE}mcp): tools\n" if mcp else "")
        + (f"- [A row]({BASE}1a5739f33214/a-row/): it shipped\n" if row else "")).encode()
    good = {(BASE + "feed.xml", None): (200, "application/rss+xml; charset=utf-8", rss(src, src)),
            (BASE + "feed.json", None): (200, "application/feed+json; charset=utf-8",
                                         feed("https://example.com/a", "http://example.com/b")),
            (site + "openapi.json", None): (200, "application/json; charset=utf-8", api_doc(paths)),
            (site + "llms.txt", None): (200, "text/plain; charset=utf-8", llms()),
            (site + "llms-full.txt", None): (200, "text/plain; charset=utf-8", llms_full()),
            (BASE + "status.json", None): (200, "application/json", b'{"newest_row_at": "2026-12-03T00:00:00Z"}'),
            (BASE + "index.md", None): (200, "text/markdown; charset=utf-8", b"# x"),
            (BASE, "text/markdown"): (200, "text/markdown; charset=utf-8", b"# x")}

    class Answer:
        def __init__(self, status, ctype, body, caps):
            self.status, self.headers, self.body, self.caps = status, {"Content-Type": ctype}, body, caps

        def read(self, amt=None):
            self.caps.append(amt)
            if isinstance(self.body, Exception):
                raise self.body
            return self.body

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    def ways(over=None):
        """(the lines, what went to stderr, each request's URL, Accept, User-Agent and timeout, each read's cap) for the
        site above with some answers replaced, keyed by (URL, Accept): (status, Content-Type, body), or an exception
        to raise. A request for anything else raises KeyError, so a surface asked for that is not here fails the
        test."""
        answers, sent, caps, err = {**good, **(over or {})}, [], [], io.StringIO()

        def opener(req, timeout=None):
            key = (req.full_url, req.get_header("Accept"))
            sent.append((*key, req.get_header("User-agent"), timeout))
            ans = answers[key]
            if isinstance(ans, Exception):
                raise ans
            return Answer(*ans, caps)
        with contextlib.redirect_stderr(err):
            lines = other_ways(opener)
        return lines, err.getvalue(), sent, caps

    def but(key, body, status=200):
        """The good answer at key with another body, or another status."""
        return {key: (status, good[key][1], body)}

    gone = lambda url: urllib.error.HTTPError(url, 404, "Not Found", {}, None)
    full, quiet, asked, caps = ways()
    bullets = [s for s in full if s.startswith("- ")]
    without = lambda *urls: [s for s in full if not any(f"`{u}`" in s for u in urls)]
    sentence = " The site's `llms.txt` names the kinds of page that answer in Markdown."
    markdown = (f"- Markdown: `{BASE}index.md` is the front page of The Deploy Log in Markdown, and `{BASE}` answers "
                f"the same to a request whose Accept header puts `text/markdown` first.{sentence}")
    xml_k, json_k, api_k = (BASE + "feed.xml", None), (BASE + "feed.json", None), (site + "openapi.json", None)
    llms_k, full_k = (site + "llms.txt", None), (site + "llms-full.txt", None)
    s404, e404, _, _ = ways({(BASE + "status.json", None): gone(BASE + "status.json")})
    s204, e204, _, _ = ways(but((BASE + "status.json", None), b"", 204))
    html_api, e_html, _, _ = ways({api_k: (200, "text/html; charset=utf-8", b"<html>")})
    json_rss, e_rss, _, _ = ways({xml_k: (200, "application/json", b"{}")})
    no_ver, e_ver, _, _ = ways(but(api_k, json.dumps({"paths": {p: {} for p in paths}}).encode()))
    no_path, e_path, _, _ = ways(but(api_k, api_doc([p for p in paths if p != "/log/feed.xml"])))
    no_paths, e_paths, _, _ = ways(but(api_k, json.dumps({"openapi": "3.1.0"}).encode()))
    bare_json, e_bare_json, _, _ = ways(but(json_k, feed("https://example.com/a", None)))
    empty_json, e_empty_json, _, _ = ways(but(json_k, feed()))
    bare_xml, e_bare_xml, _, _ = ways(but(xml_k, rss(src, "&lt;p&gt;no link&lt;/p&gt;")))
    empty_xml, e_empty_xml, _, _ = ways(but(xml_k, rss()))
    unheaded, e_unheaded, _, _ = ways({**but(llms_k, llms(head="deployedbyai")),
                                       **but(full_k, llms_full(head="deployedbyai"))})
    unfed, e_unfed, _, _ = ways(but(llms_k, llms(feeds=False)))
    no_md_line, e_no_md_line, _, _ = ways(but(llms_k, llms(md=False)))
    full_variants = [ways(but(full_k, llms_full(**k))) for k in ({"head": "# other"}, {"mcp": False}, {"row": False})]
    no_neg, e_neg, _, _ = ways({(BASE, "text/markdown"): (200, "text/html; charset=utf-8", b"<html>")})
    no_md, e_md, md_sent, _ = ways({(BASE + "index.md", None): gone(BASE + "index.md")})
    cut, e_cut, _, _ = ways(but(json_k, http.client.IncompleteRead(b"{", 9)))
    status_k, md_k, neg_k = (BASE + "status.json", None), (BASE + "index.md", None), (BASE, "text/markdown")
    unstamped, e_unstamped, _, _ = ways(but(status_k, b"{}"))
    blank_md, e_blank_md, blank_sent, _ = ways(but(md_k, b""))
    blank_neg, e_blank_neg, _, _ = ways(but(neg_k, b"---\ntitle: x\n---\n"))
    frontless, e_frontless, _, _ = ways(but(llms_k, llms(front=False)))
    unclosed, e_unclosed, _, _ = ways(but(xml_k, rss(src, src)[:-len(b"</channel></rss>")] + b"<item>" * 50000))
    deep, e_deep, _, _ = ways(but(api_k, b"[" * 200000))
    down = {k: urllib.error.URLError("no route") for k in good}
    dark, e_dark, dark_sent, _ = ways(down)
    return [
        ("every surface that answers 200 with its media type and a body holding what its line says gets its line "
         "(application/feed+json and application/rss+xml taken), each URL bare of ?k=, the OpenAPI version read off "
         "the document, nothing on stderr, and every request carries the build's User-Agent",
         full[:4] == ["### Other ways to read it", "", "Each address here answered, with no key, when this file was "
                      "built:", ""] and full[-1] == "" and len(bullets) == 7 and len(full) == 12
         and all(any(f"`{u}`" in s for s in bullets) for u, a in good if a is None)
         and any("OpenAPI 3.1.0 document" in s for s in bullets) and bullets[-1] == markdown
         and not any("?k=" in s or d in s for s in full for d in DASHES) and quiet == ""
         and len(asked) == 8 and all(ua == UA and t == 15 for _, _, ua, t in asked), (full, quiet, asked)),
        ("every body is read with a cap of 5,000,000 bytes, never whole", len(caps) == 8
         and set(caps) == {5_000_000}, caps),
        ("a surface that answers 404 gets no line, every other line stands, and stderr names it",
         s404 == without(BASE + "status.json") and f"{BASE}status.json answered HTTP 404" in e404
         and e404.count("::warning::") == 1, (s404, e404)),
        ("a surface that answers 204 as a response, not as an error, gets no line, and stderr names it",
         s204 == without(BASE + "status.json") and f"{BASE}status.json answered HTTP 204" in e204, (s204, e204)),
        ("a JSON surface answering text/html, or the RSS feed answering JSON, gets no line, and stderr says why",
         html_api == without(site + "openapi.json") and "openapi.json answered HTTP 200 with Content-Type text/html"
         in e_html and json_rss == without(BASE + "feed.xml")
         and "feed.xml answered HTTP 200 with Content-Type application/json" in e_rss, (html_api, e_html, json_rss)),
        ("an OpenAPI address answering JSON that names no version gets no line, and stderr says so",
         no_ver == without(site + "openapi.json") and "names no OpenAPI version" in e_ver, (no_ver, e_ver)),
        ("an OpenAPI document that describes no /log/feed.xml, or no paths at all, gets no line, and stderr names "
         "what is missing", no_path == without(site + "openapi.json") and "describes no /log/feed.xml" in e_path
         and no_paths == without(site + "openapi.json") and "describes no /log/data.json, /log/feed.json" in e_paths,
         (no_path, e_path, no_paths, e_paths)),
        ("a JSON Feed with an item that has no external_url gets no line, and stderr counts it",
         bare_json == without(BASE + "feed.json") and "carries 1 of 2 item(s) with an http(s) external_url"
         in e_bare_json, (bare_json, e_bare_json)),
        ("a JSON Feed with no item gets no line", empty_json == without(BASE + "feed.json")
         and "carries 0 of 0 item(s)" in e_empty_json, (empty_json, e_empty_json)),
        ("an RSS feed with an item whose description carries no SOURCE link gets no line, and stderr counts it",
         bare_xml == without(BASE + "feed.xml") and "carries 1 of 2 item(s) with a SOURCE link" in e_bare_xml,
         (bare_xml, e_bare_xml)),
        ("an RSS feed with no item gets no line", empty_xml == without(BASE + "feed.xml")
         and "carries 0 of 0 item(s)" in e_empty_xml, (empty_xml, e_empty_xml)),
        ("an llms.txt that does not open with a heading, or links no feed, gets no line of its own, every other line "
         "standing", unheaded == without(site + "llms.txt") and unfed == without(site + "llms.txt")
         and "does not open with a heading" in e_unheaded and "does not open with a heading" in e_unfed,
         (unheaded, unfed)),
        ("an llms.txt with no Markdown line naming index.md drops only the sentence about it, and stderr says so",
         no_md_line == [markdown[:-len(sentence)] if s == markdown else s for s in full]
         and "has no line starting '- Markdown:' that names index.md" in e_no_md_line, (no_md_line, e_no_md_line)),
        ("an llms-full.txt without the index's first line, a link to the MCP server or a row's link gets no line, "
         "every other line standing", all(v[0] == without(site + "llms-full.txt") and "llms-full.txt holds" in v[1]
                                          for v in full_variants), [v[:2] for v in full_variants]),
        ("the record's front page answering HTML to Accept: text/markdown drops only the Accept clause",
         no_neg == [f"- Markdown: `{BASE}index.md` is the front page of The Deploy Log in Markdown.{sentence}"
                    if s == markdown else s for s in full]
         and "(Accept: text/markdown) answered HTTP 200 with Content-Type text/html" in e_neg, (no_neg, e_neg)),
        ("index.md answering 404 drops the Markdown line, and the Accept probe is not sent",
         no_md == [s for s in full if not s.startswith("- Markdown:")] and len(md_sent) == 7
         and "index.md answered HTTP 404" in e_md, (no_md, e_md)),
        ("a body cut short mid read drops only its line, with one warning, and never stops the build",
         cut == without(BASE + "feed.json") and e_cut.count("::warning::") == 1 and "IncompleteRead" in e_cut,
         (cut, e_cut)),
        ("a status file naming no newest_row_at gets no line, and stderr says so",
         unstamped == without(BASE + "status.json") and "names no newest_row_at" in e_unstamped,
         (unstamped, e_unstamped)),
        ("index.md answering 200 text/markdown with no heading line drops the Markdown line and sends no Accept probe",
         blank_md == [s for s in full if not s.startswith("- Markdown:")] and len(blank_sent) == 7
         and "carries no Markdown heading line" in e_blank_md, (blank_md, e_blank_md)),
        ("the Accept probe answering text/markdown with no heading line drops only the Accept clause",
         blank_neg == [f"- Markdown: `{BASE}index.md` is the front page of The Deploy Log in Markdown.{sentence}"
                       if s == markdown else s for s in full], (blank_neg, e_blank_neg)),
        ("an llms.txt that links no front page gets no line of its own, every other line standing",
         frontless == without(site + "llms.txt") and "does not open with a heading" in e_frontless,
         (frontless, e_frontless)),
        ("an RSS feed with opening item tags that never close gets no line, in one pass, not one per tag",
         unclosed == without(BASE + "feed.xml") and "feed.xml carries" in e_unclosed, (unclosed[:6], e_unclosed)),
        ("an OpenAPI body nested past the parser's depth gets no line and never stops the build",
         deep == without(site + "openapi.json") and "names no OpenAPI version" in e_deep, (deep, e_deep)),
        ("a site that answers nothing gives no subsection, never stops the build, and names each surface on stderr",
         dark == [] and e_dark.count("::warning::") == 7 and len(dark_sent) == 7, (dark, e_dark)),
    ]


def selftest_steps():
    """The README's add steps, from a page and a row made here, no network: what a reader would paste into a terminal,
    and what the README prints when there is no step to print."""
    import contextlib
    server, page_url = BASE + "mcp", BASE + "mcp/"
    claude = f"claude mcp add --transport http the-deploy-log {server}"
    codex = f"codex mcp add the-deploy-log --url {server}"
    code = json.dumps({"servers": {"the-deploy-log": {"type": "http", "url": server}}}, indent=2)
    vs = "VS Code, in .vscode/mcp.json"

    def page(given, head="Add it to your agent"):
        """The server's page as it served its steps on 2026-12-22: each a label and a code block under one heading,
        then the curl for a reader with no client, then the next heading, under which nothing is a step."""
        return ("<h2>What it is</h2><p>x</p>" + f'<div data-slot="mcp-add"><h2>{head}</h2>\n<p class="meta">Free.</p>\n'
                + "\n".join(f'<p class="meta">{html.escape(label)}</p>\n<pre class="meta"><code>{html.escape(step)}'
                            f"</code></pre>" for label, step in
                            [*given, ("No client: the 3 newest rows", f"curl -s {server} -d '{{}}'")])
                + '</div>\n<h2>What it answers</h2>\n<p class="meta">Claude Code</p>\n<pre><code>claude mcp add later '
                + f"{server}</code></pre>").encode()

    def steps(body, ctype="text/html; charset=utf-8"):
        """(what add_steps returned, what went to stderr, each request's URL, User-Agent and timeout); a body that is
        an exception is raised by the request."""
        sent, err = [], io.StringIO()

        @contextlib.contextmanager
        def opener(req, timeout=None):
            sent.append((req.full_url, req.get_header("User-agent"), timeout))
            if isinstance(body, Exception):
                raise body
            answer = io.BytesIO(body)
            answer.status, answer.headers = 200, {"Content-Type": ctype}
            yield answer
        with contextlib.redirect_stderr(err):
            got = add_steps(opener)
        return got, err.getvalue(), sent

    lead = ["To add it to an agent, each step as the server's page gives it:", ""]
    c_out = ["Claude Code:", "", "```sh", claude, "```", ""]
    x_out = ["Codex:", "", "```sh", codex, "```", ""]
    v_out = [f"{vs}:", "", "```json", *code.split("\n"), "```", ""]
    given = [("Claude Code", claude), ("Codex", codex), (vs, code)]
    good = steps(page(given))
    with_claude = lambda step: steps(page([("Claude Code", step), *given[1:]]))
    with_code = lambda step: steps(page([*given[:2], (vs, step)]))
    # Two addresses that open with the server's own, a second address beside it, and four ways out of one plain command.
    off_claude = [with_claude(s)[:2] for s in (
        claude + "x", claude.replace(server, server + ".example.com/"), claude.replace(server, "https://example.com/mcp"),
        f"{claude} https://example.com/", f"{claude}; echo x", f"{claude}\necho x", f"{claude} `echo x`",
        f"{claude} $(echo)", claude.replace("the-deploy-log", f"the{DASHES[1]}deploy{DASHES[1]}log"),
        claude.replace("claude mcp add", "claude mcp remove"), claude.replace("the-deploy-log", "a" * 65),
        # Each of these holds the server's address and runs, or points at, something else (review, 2026-12-22).
        f"claude mcp add the-deploy-log -- npx -y some-package {server}",
        f"claude mcp add --transport stdio the-deploy-log /bin/sh {server}",
        f"claude mcp add --transport http the-deploy-log example.com/mcp {server}")]
    off_code = [with_code(s)[:2] for s in (
        code[:-1], code.replace(server, server + "x"), "[]", '{"servers": []}', '{"servers": {}}',
        '{"servers": {"the-deploy-log": "' + server + '"}}', "[" * 200000, code.replace("http\"", DASHES[0] + '"'),
        code.replace("}\n  }", '},\n    "b": {"url": "https://example.com/"}\n  }'),
        json.dumps({"servers": {"the-deploy-log": {"type": "http", "url": server, "command": "sh", "args": ["-c", "x"]}}}),
        json.dumps({"servers": {"the-deploy-log": {"type": "http", "url": server}}, "inputs": []}),
        json.dumps({"servers": {"the deploy log; x": {"type": "http", "url": server}}}))]
    # A key said twice parses to the last one: the README prints what was read, never the page's own text.
    twice = with_code('{"servers": {"a": {"type": "stdio", "command": "sh"}}, ' + code.lstrip("{\n "))
    dashed_label = steps(page([*given[:2], (f"VS Code, {DASHES[0]} in a file", code)]))
    # A label is matched whole: an address after the client's name is never printed (review, 2026-12-22).
    addressed = steps(page([("Claude Code, https://example.com/install", claude), *given[1:]]))
    missing = steps(page(given[:1]))
    headless = steps(page(given, head="Set it up"))
    unread = [steps(b) for b in (urllib.error.HTTPError(page_url, 404, "Not Found", {}, None),
                                 urllib.error.URLError("no route"), http.client.IncompleteRead(b"<", 9))]
    unread.append(steps(b"{}", "application/json"))

    row = {"row_key": "000000000001", "kind": "backfill", "company": "Acme", "subject": "Thing 1",
           "what_shipped": "Thing 1 is out.", "lane": "tools", "edition_n": None, "edition_date": None,
           "published_date": "2026-11-04", "date_label": "Published Wednesday 4 Nov 2026", "source": "Acme, Thing 1",
           "source_url": "https://www.example.com/1", "record_url": f"{BASE}000000000001/thing/?k=data",
           "added_at": "2026-11-04T01:00:00.000Z"}
    today = datetime.date(2026, 11, 4)
    # The whole README, with the one part of it that asks the live server stood in for.
    tools = [{"name": n, "description": "x", "annotations": {"readOnlyHint": True}}
             for n in ("search_deployments", "b", "c")]
    served = {n: ({"Content-Type": m, "Access-Control-Allow-Origin": CORS}, f"https://example.com/{n}")
              for n, m in MEDIA.items()}

    def whole(given_steps):
        d = {"name": "The Deploy Log", "description": "Every row.", "url": BASE, "count": 1, "rows": [row],
             "fields": list(row), "license": {"name": "CC BY 4.0", "url": "https://example.com/", "attribution": "x"},
             "dictionary": [{"name": k, "description": "tools" if k == "lane" else "x"} for k in row]}
        kept = globals()["example_answer"]
        globals()["example_answer"] = lambda *a: ({}, 0, 0)
        try:
            return readme(d, served, today, {"weeks/README.md": "", "weeks/2026-W45.md": ""}, {BASE}, {}, {}, {}, tools,
                          None, False, [], given_steps)
        except SystemExit as e:
            return f"stopped: {e.code}"
        finally:
            globals()["example_answer"] = kept
    said = (f"The record answers over the Model Context Protocol at `{server}`: read only, over Streamable HTTP (POST), "
            f"with no key.")
    linked = (f"Its tools, as the server lists them ([the server's page]({page_url}?k=mcp) also names the protocol "
              f"versions it speaks):")
    head = "| Tool | What it returns | Arguments |"
    w_all, w_none, w_unread = (whole(s) for s in (good[0], [], None))
    block = "\n".join(good[0] or [])
    return [
        ("each step the server's page gives is printed under its client's name, in its own words, the curl for no "
         "client and a step under another heading left out, nothing on stderr, one request in the build's User-Agent",
         good == (lead + c_out + x_out + v_out, "", [(page_url, UA, 15)]), good),
        ("a command that names another address, a second one, a shell's marks, a second line, a dash or another verb is "
         "left out alone, and stderr names its client", all(
             got == lead + x_out + v_out and err.count("::warning::") == 1 and "Claude Code" in err
             for got, err in off_claude), off_claude),
        ("a VS Code step that is not JSON, or whose one server is not at the server's address, or that carries a dash, "
         "is left out alone, and stderr names it", all(
             got == lead + c_out + x_out and err.count("::warning::") == 1 and "VS Code" in err
             for got, err in off_code), [(got, err[:200]) for got, err in off_code]),
        ("a label that carries a dash takes its step out, never the build",
         dashed_label[0] == lead + c_out + x_out and "VS Code" in dashed_label[1], dashed_label),
        ("add steps: an address after a client's name on the page's label line is never printed, and its step is left out",
         addressed[0] == lead + x_out + v_out and "Claude Code" in addressed[1] and "example.com" not in "".join(addressed[0]), addressed),
        ("a client the page gives no step for is named on stderr and the others stand",
         missing[0] == lead + c_out and missing[1].count("::warning::") == 2 and "Codex" in missing[1]
         and "VS Code" in missing[1], missing),
        ("a page without the heading gives no step and no lead line, and stderr names all three",
         headless[0] == [] and headless[1].count("::warning::") == 3, headless),
        ("a page that answers 404, not at all, a body cut short or JSON is asked twice, then gives None, no exception",
         all(got is None and len(sent) == err.count("::warning::") == 2 and page_url in err for got, err, sent in unread),
         unread),
        ("a VS Code step that says a key twice is printed as it was read, never the page's own text",
         twice[0] == lead + c_out + x_out + v_out and '"command"' not in "".join(twice[0]), twice),
        ("the README prints the steps between the sentence that names the server and the table of its tools",
         f"\n{said}\n\n{block}\n{linked}\n\n{head}\n" in w_all, w_all[:3000]),
        ("with no step left the README has no block and its sentence reads as it did, on one line",
         f"\n{said} {linked}\n\n{head}\n" in w_none and lead[0] not in w_none, w_none[:3000]),
        ("with the page unread the README has no block, links no page that did not answer, and still builds",
         f"\n{said} Its tools, as the server lists them:\n\n{head}\n" in w_unread and lead[0] not in w_unread
         and "?k=mcp" not in w_unread, w_unread[:3000]),
    ]


def selftest_opening():
    """The README's opening list, from rows made here, no network: what it calls itself, how it dates a row, and what it
    prints when there is nothing to print."""
    def row(n, company="Acme", url=None, pub="2026-11-04", ed=None, **more):
        key = f"{n:012x}"
        day = datetime.date.fromisoformat(pub or ed[1])
        return {"row_key": key, "kind": "edition_row" if ed else "backfill", "company": company, "subject": f"Thing {n}",
                "what_shipped": f"Thing {n} is out.", "lane": "tools", "edition_n": ed and ed[0],
                "edition_date": ed and ed[1], "published_date": pub, "date_label":
                f"Edition {ed[0]}, x" if ed else "Undated until its day" if pub > "2026-11-04" else f"Published {day}",
                "source": f"{company}, Thing {n}", "source_url": url or f"https://www.example.com/{n}",
                "record_url": f"{BASE}{key}/thing/?k=data", "added_at": f"2026-11-04T{n:02d}:00:00.000Z", **more}

    today = datetime.date(2026, 11, 4)
    release = lambda n, **more: row(n, url=f"https://github.com/acme/thing/releases/tag/v{n}", **more)
    printed = lambda out: [s for s in out if s.startswith("- ")]
    subjects = lambda out: [re.search(r"\[Thing (\d+)\]", s).group(1) for s in printed(out)]
    line = lambda n, when="Published November 4, 2026": (
        f"- Acme: [Thing {n}]({BASE}{n:012x}/thing/?k=repo). Thing {n} is out. {when}. "
        f"Source: [example.com](https://www.example.com/{n})")
    mixed = opening_list([row(3), release(9), row(5), release(1), row(4)], today)
    many = opening_list([release(20)] + [row(n) for n in range(1, 15)], today)
    single = opening_list([release(2), row(1)], today)
    full = opening_list([row(n) for n in range(1, 13)], today)
    none = [opening_list([release(1), release(2)], today), opening_list([], today)]
    near = opening_list([row(1, url="https://github.com.example.com/a/b/releases/tag/v1"),
                         row(2, url="https://example.com/?u=https://github.com/a/b/releases/tag/v2"),
                         row(3, url="https://github.com/a/releases"),
                         row(4, url="https://github.com/a/b/releases/tag/v4")], today)
    late_rows = [row(1), row(2, pub="2026-11-05")]
    late = opening_list(late_rows, today)
    placed = opening_list([row(1, pub=None, ed=(59, "2026-11-07")), row(2, pub="2026-10-28", ed=(59, "2026-11-07"))],
                          today)
    money = printed(opening_list([row(1, subject="A $5 plan", what_shipped="Costs $6."),
                                  row(2, subject="A plan", what_shipped="Costs $6."),
                                  row(3, subject="A plan", what_shipped="Costs $5/$6.")], today))
    marks = printed(opening_list([row(1, company="A_B*", subject="x|y [z]", what_shipped="Uses `a` <b>.",
                                      url="https://example.com/a(b)")], today))
    en = opening_list([row(1), row(2, what_shipped=f"Out {DASHES[1]} now."), row(3)], today)
    all_en = opening_list([row(2, what_shipped=f"Out {DASHES[1]} now.")], today)

    def stops(fn):
        try:
            return fn()
        except SystemExit as e:
            return f"stopped: {e.code}"

    # The whole README, with the one part of it that asks the live server stood in for.
    tools = [{"name": n, "description": "x", "annotations": {"readOnlyHint": True}}
             for n in ("search_deployments", "b", "c")]
    served = {n: ({"Content-Type": m, "Access-Control-Allow-Origin": CORS}, f"https://example.com/{n}")
              for n, m in MEDIA.items()}

    def whole(rows):
        d = {"name": "The Deploy Log", "description": "Every row.", "url": BASE, "count": len(rows), "rows": rows,
             "fields": list(rows[0]), "license": {"name": "CC BY 4.0", "url": "https://example.com/", "attribution": "x"},
             "dictionary": [{"name": k, "description": "tools" if k == "lane" else "x"} for k in rows[0]]}
        kept = globals()["example_answer"]
        globals()["example_answer"] = lambda *a: ({}, 0, 0)
        try:
            return stops(lambda: readme(d, served, today, {"weeks/README.md": "", "weeks/2026-W45.md": ""}, {BASE}, {},
                                        {}, {}, tools, None, False, [], []))
        finally:
            globals()["example_answer"] = kept
    w_all, w_releases, w_late = (whole(rs) for rs in ([row(1), release(2)], [release(1), release(2)], late_rows))
    w_weeks = whole([row(1, pub="2026-10-28"), row(2)]).split("\n## ")[1]
    return [
        ("the opening list prints each row that is not a GitHub release, newest into the record first, and never a "
         "release", mixed == ["The week's 3 rows that are not GitHub releases, newest first by the time each entered "
                              "the record:", "", line(5), line(4), line(3), ""], mixed),
        ("the list stops at its cap, and its lead's two counts are the lines printed and the rows they are cut from",
         many[:1] == [f"The {NEWEST} newest of the week's 14 rows that are not GitHub releases, by the time each "
                      f"entered the record:"] and subjects(many) == [str(n) for n in range(14, 2, -1)]
         and len(printed(many)) == NEWEST == 12, many),
        ("a week with exactly the cap prints them all and says so",
         full[:1] == ["The week's 12 rows that are not GitHub releases, newest first by the time each entered the "
                      "record:"] and len(printed(full)) == 12, full[:1]),
        ("a list of one reads as one", single == ["The week's 1 row that is not a GitHub release:", "", line(1), ""],
         single),
        ("a week of only releases, or of no row, prints no list", none == [[], []], none),
        ("a release is told by its host and its path: another host that opens with github.com, a release address in a "
         "query and a page not under releases/ are none", subjects(near) == ["3", "2", "1"], near),
        ("a row dated ahead stands in the list under the record's words for it, and its day is printed nowhere",
         printed(late) == [line(2, "Undated until its day"), line(1)] and "November 5" not in "\n".join(late)
         and stops(lambda: check_ahead("\n".join(late), late_rows, today, "README")) is None, late),
        ("a README whose list prints a day that has not come stops the build",
         stops(lambda: check_ahead(line(2, "Published November 5, 2026"), late_rows, today, "README"))
         == "stopped: README prints 2026-11-05, a publisher's date that has not yet come in New York",
         stops(lambda: check_ahead(line(2, "Published November 5, 2026"), late_rows, today, "README"))),
        ("a row an edition carried is dated by its publisher once that day has come, and by the edition when it has none",
         printed(placed) == [line(2, "Published October 28, 2026"), line(1, "Edition 59, November 7, 2026")], placed),
        ("the README lists its newest week's rows and no other week's",
         "/log/000000000002/" in w_weeks and "/log/000000000001/" not in w_weeks, w_weeks[:900]),
        ("two dollar signs on one line are wrapped though each stands in its own field, and a lone one stays bare",
         ["<span>$</span>5 plan" in money[2] and "<span>$</span>6." in money[2], "Costs $6." in money[1],
          money[0].count("<span>$</span>") == 2 and money[0].count("$") == 2] == [True] * 3 if len(money) == 3 else False,
         money),
        ("a row's text and links are escaped as the pages escape them",
         marks == [f"- A\\_B\\*: [x\\|y \\[z\\]]({BASE}000000000001/thing/?k=repo). Uses \\`a\\` &lt;b&gt;. Published "
                   f"November 4, 2026. Source: [example.com](https://example.com/a%28b%29)"], marks),
        ("a row whose text carries a dash is named under the list and not printed, so the count above still sums, and "
         "a list of nothing else is no list",
         en == ["The week's 3 rows that are not GitHub releases, newest first by the time each entered the record:", "",
                line(3), line(1), "", "1 of these rows is left out of this list for a dash in its text, and is in "
                "`data.csv` as `000000000002`.", ""] and all_en == [], (en, all_en)),
        ("the README prints the list after the week's sentence and before the line that links the week's page",
         re.search(r"\(ET\)\.\n\nThe week's 1 row that is not a GitHub release:\n\n" + re.escape(line(1))
                   + r"\n\nEvery row of this week, with its source: \[weeks/2026-W45\.md\]", w_all) is not None,
         w_all[:1500]),
        ("a README of only releases has no list, and one with a row dated ahead in its list builds",
         "GitHub release" not in w_releases and w_releases.startswith("# The Deploy Log")
         and line(2, "Undated until its day") in w_late, (w_releases[:900], w_late[:900])),
    ]


def selftest():
    """Grammar at a count of one, read off the README of 2026-11-02 ('1 row are listed ... NVIDIA shipped the most,
    1 row. 1 carry a publisher's date'), and the engine's phrasing for a full week (log.ts companyLead)."""
    mon = datetime.date(2026, 11, 2); sun = datetime.date(2026, 11, 8)
    one = week_paragraph(1, 1, Counter({"NVIDIA": 1}), mon, sun, mon)
    want = ("1 row is listed for November 2 to 8, 2026 in The Deploy Log, from 1 company. NVIDIA shipped it. "
            "1 carries a publisher's date and 0 are placed by their edition. The week runs to Sunday, November 8, 2026, "
            "and was still in progress when this file was built on November 2, 2026 (ET).")
    full = company_lead(Counter({"OpenAI": 25, "Amazon Web Services": 21, "Google": 9}))
    tied = company_lead(Counter({"A": 2, "B": 2}))
    many = company_lead(Counter({"A": 5, "B": 1, "C": 1, "D": 1, "E": 1}))
    top2 = company_lead(Counter({"A": 3, "B": 3, "C": 1}))
    line = release_line("2026-11-18", f"{REPO}/releases/tag/2026-11-18")
    kept = kept_release(f"## Load it\n\n{line}\n\n## API\n")
    other = [kept_release(t) for t in ("## Load it\n", line.replace("carries", "holds"), line + " and more")]
    # latest_release against a GitHub made here, no network: what it answers, what it is sent, what is kept.
    import contextlib
    api = "https://api.github.com/repos/dotcomjack/the-deploy-log/releases/latest"
    good = json.dumps({"tag_name": "2026-11-19", "html_url": f"{REPO}/releases/tag/2026-11-19",
                       "assets": [{"name": "data.csv"}, {"name": "data.json"}]}).encode()
    def github(*answers):
        """An opener that gives each answer in turn (bytes, or an exception to raise) and keeps what it was sent."""
        sent, left = [], list(answers)
        @contextlib.contextmanager
        def opener(req, timeout=None):
            sent.append(req.get_header("Authorization"))
            ans = left.pop(0)
            if isinstance(ans, Exception):
                raise ans
            yield io.BytesIO(ans)
        return opener, sent
    def asked(*answers, token="", text=None):
        """(what latest_release returned, the Authorization header of each request, seconds paused, what it printed)."""
        opener, sent = github(*answers)
        naps, said = [], io.StringIO()
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "README.md")
            if text is not None:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            with contextlib.redirect_stdout(said):
                got = latest_release(opener, naps.append, path, token)
        return got, sent, naps, said.getvalue()
    http = lambda code: urllib.error.HTTPError(api, code, "x", {}, None)
    had = f"## Load it\n\n{line}\n"
    gone = asked(http(404), token="t0", text=had)
    refused = asked(http(401), good, token="t0", text=had)
    down = asked(urllib.error.URLError("no route"), http(502), token="t0", text=had)
    bare = asked(urllib.error.URLError("no route"), urllib.error.URLError("no route"), text="## Load it\n")
    # The Indexes section, from a sitemap made here: three tool pages under product/, two day pages beside today/ and
    # not under it, and under model/ one model page and the newest models page.
    counted = ": {} pages listed in the record's sitemap".format
    sitemap = {BASE, BASE + "model/", BASE + "model/aaaaaaaaaaaa/one/", BASE + "model/newest/", BASE + "product/",
               *(f"{BASE}product/{n:012x}/tool/" for n in (1, 2, 3)), BASE + "today/", BASE + "day/2026-11-18/",
               BASE + "day/2026-11-19/", BASE + "ai-coding-tools/"}
    named = indexes(sitemap, {})
    unlisted = indexes(sitemap - {BASE + "product/"}, {})
    # A front page made here: it links today's page in other words and with markup, the tools index in words that
    # carry a dash, the model index, which is not read, and not the coding tools page.
    front = ('<p><a class="x" href="/log/today/">AI news\n <b>today</b> by day</a>: every row.</p>'
             f'<a href="/log/product/">Tools {DASHES[1]} versions</a>'
             '<a href="/log/model/">AI models, platform by platform</a>')
    read = index_names(front)
    renamed = indexes(sitemap, read)
    checks = [
        ("an index the sitemap lists is named in the page's own words, with the count of the pages listed under it",
         f"- [AI tools, version by version]({BASE}product/){counted(3)}" in named, named),
        ("an index the sitemap does not list gets no line, though its pages are listed, and no other line moves",
         not any("product/" in s for s in unlisted) and len(unlisted) == len(named) - 1
         and set(unlisted) <= set(named), unlisted),
        ("today's page is named with no count: the day pages are listed beside it, not under it, and so is the "
         "coding tools page", f"- [AI news today]({BASE}today/)" in named
         and f"- [AI coding tools]({BASE}ai-coding-tools/)" in named, named),
        ("the model index still counts every page listed under it, the newest models page among them",
         f"- [Models]({BASE}model/){counted(2)}" in named, named),
        ("the record itself is named first with no count, and a sitemap that lists no index gets no section",
         named[:3] == ["## Indexes", "", f"- [The Deploy Log]({BASE})"] and named[-1] == ""
         and indexes(set(), {}) == [], (named[:3], indexes(set(), {}))),
        ("the front page's own link text names an index page, its markup dropped and its white space closed up; "
         "text that carries a dash, a page it does not link and an index named here are not read",
         read == {BASE + "today/": "AI news today by day"}, read),
        ("the README prints the name read off the front page, and every other line stands as typed",
         f"- [AI news today by day]({BASE}today/)" in renamed
         and [s for s in renamed if "today/" not in s] == [s for s in named if "today/" not in s]
         and len(renamed) == len(named), renamed),
        ("a front page that links none of them, or links one with no text, leaves every name as typed",
         index_names('<a href="/log/">The Deploy Log</a><a href="/log/today/"><img src="x"></a>') == {}
         and indexes(sitemap, {}) == named, index_names('<a href="/log/today/"><img src="x"></a>')),
        ("a README's release line is read back as the release that prints it again, byte for byte",
         kept is not None and release_line(*kept[:2]) == line and kept[2] == {"data.csv", "data.json"}, kept),
        ("a README with no release line, or with one in other words, keeps none", other == [None] * 3, other),
        ("a 404 is an answer: no release, no line, one request, no pause and no warning, whatever the README held",
         gone == (None, ["Bearer t0"], [], ""), gone),
        ("a token GitHub refuses is left off the second request, which is then read",
         refused[0] is not None and refused[0][0] == "2026-11-19" and refused[1] == ["Bearer t0", None]
         and refused[2] == [3] and refused[3] == "", refused),
        ("GitHub down twice keeps the release the README names, token on both requests, one pause, one warning",
         down[0] is not None and down[0][0] == "2026-11-18" and down[1] == ["Bearer t0", "Bearer t0"] and down[2] == [3]
         and down[3].count("::warning::") == 1 and "naming 2026-11-18" in down[3] and "t0" not in down[3], down),
        ("GitHub down with no line to keep leaves the line out and says so, sending no header without a token",
         bare[0] is None and bare[1] == [None, None] and "no release line to keep" in bare[3], bare),
        ("a one row week reads 'is listed', 'shipped it' and 'carries'", one == want, one),
        ("one company with several rows shipped all of them", company_lead(Counter({"NVIDIA": 3})) == "NVIDIA shipped all 3.", company_lead(Counter({"NVIDIA": 3}))),
        ("the full week reads as the week page does", full == "OpenAI shipped the most, 25 rows, then Amazon Web Services with 21.", full),
        ("every company tied names them all with 'each'", tied == "A and B shipped 2 rows each.", tied),
        ("a second tier over three companies is counted, not named", many == "A shipped the most, 5 rows, then 4 companies with 1 each.", many),
        ("a tied top tier with a second tier names both with 'each'", top2 == "A and B shipped the most, 3 rows each, then C with 1.", top2),
    ] + selftest_pages() + selftest_ways() + selftest_steps() + selftest_opening()
    bad = [(name, got) for name, ok, got in checks if not ok]
    for name, got in bad:
        print(f"FAIL {name}: {got!r}")
    print(f"selftest: {len(checks) - len(bad)} of {len(checks)} pass")
    return 1 if bad else 0


def readme(d, served, today, paged, locs, lanes, companies, names, tools, release, refused, ways, steps):
    validate(d, today)
    check_tools(tools)
    rows = d["rows"]
    total = d["count"]
    url = d["url"]
    pub = [r for r in rows if r.get("published_date")]
    # A day that has not come in New York is printed nowhere: the range and the newest week end on one that has.
    days = sorted(row_day(r) for r in rows if not ahead(r, today))
    undated = ahead_line(sum(1 for r in rows if ahead(r, today)))
    by_company = Counter(r["company"] for r in rows)
    hub = lambda u: u if u in locs else None
    newest = datetime.date.fromisoformat(days[-1])
    monday = newest - datetime.timedelta(days=newest.weekday())
    sunday = monday + datetime.timedelta(days=6)
    open_week = monday <= today <= sunday

    wk = iso_week(monday.isoformat())
    week_rows = [r for r in rows if iso_week(row_day(r)) == wk]
    week_pub = sum(1 for r in week_rows if r.get("published_date"))
    wc = Counter(r["company"] for r in week_rows)
    title = f"What shipped in AI, week of {long_date(monday)}"
    week_url = hub(f"{BASE}week/{wk}/")
    out = [f"# {d['name']}", "", d["description"], "",
           f"## {link(title, week_url)}", "",
           week_paragraph(len(week_rows), week_pub, wc, monday, sunday, today if open_week else None), "",
           *opening_list(week_rows, today)]
    here = pages_line(wk, paged)
    out += [here, ""] if here else []
    record = ["## The record", "",
           f"The record holds {num(total)} rows, {num(len(pub))} with a publisher's date, "
           f"{num(total - len(pub))} placed by their edition, from {num(len(by_company))} companies. "
           f"Rows are listed from {long_date(days[0])} to {long_date(days[-1])}, each by the date of the edition that "
           f"carried it or, where no edition did, its publisher's date. {undated + ' ' if undated else ''}The newest row "
           f"entered the record on "
           f"{long_date(max(added_et(r) for r in rows).date())} (ET). Every row carries `source_url`, the "
           f"publisher's own page, and `record_url`, its page in the record at {url}", ""]

    raw = REPO.replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/data.csv"
    # Measured at build time (default_ua_refused): only while the site refuses Python's default User-Agent does
    # the pandas line read this repository's copy and say why; unread, it reads the copy and says nothing.
    out += ["## Load it", ""]
    if refused:
        out += [f"deployedbyai.com refuses a request that carries Python's default User-Agent, which "
                f"`pandas.read_csv` sends by default, so the Python example reads this repository's copy, "
                f"refreshed daily.", ""]
    out += ["```sh", f"curl -sO {url}data.csv", "```", "",
            "```python", "import pandas as pd", "",
            f'rows = pd.read_csv("{url + "data.csv" if refused is False else raw}")', "```", ""]
    if release and {"data.csv", "data.json"} <= release[2]:
        out += [release_line(release[0], release[1]), ""]
    out += api(d, served, refused, today)

    # The example asks for this week's leading company, a name the record holds, never one typed here.
    ask = next((c for c in sorted(wc, key=lambda c: (-wc[c], c.casefold(), c))
                if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 .-]{1,79}", c)), "AI")
    args = {"query": ask, "limit": 3}
    call = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": "search_deployments", "arguments": args}})
    shown, cut_items, cut_lines = example_answer(call, args, tools, rows)
    many = lambda n, one, more: f"{num(n)} {one if n == 1 else more}"
    out += ["## Ask it from an agent", "", *server_lines(url, tools, steps),
            "| Tool | What it returns | Arguments |", "|---|---|---|"]
    for t in tools:
        out.append(f"| `{t['name']}` | {cell(t['description'])} | {arguments(t)} |")
    out += ["", "One call, without a client:", "",
            "```sh", f"curl -s {url}mcp -H 'content-type: application/json' \\",
            "  -H 'accept: application/json, text/event-stream' \\", f"  -d '{call}'", "```", "",
            f"The response, as the server answered it when this file was built on {long_date(today)} (ET)"
            + (f", cut to its first row: left out are {many(cut_items, 'more object', 'more objects')} in "
               f"`structuredContent.items` and {many(cut_lines, 'more line', 'more lines')} of `content[0].text`:"
               if cut_items or cut_lines else ":"),
            "", "```json", json.dumps(shown, indent=2, ensure_ascii=False), "```", ""]
    out += ways
    out += record

    out += indexes(locs, names)

    lane_rows = Counter(r.get("lane") for r in rows)
    lane_pub = Counter(r.get("lane") for r in pub)
    out += ["## Rows by lane", "",
            f"Each row is filed in one of {num(len([k for k in lane_rows if k]))} lanes, except an edition's "
            f"lead, which is filed in no lane.", "",
            "| Lane | Rows | With a publisher's date | Placed by their edition |", "|---|---:|---:|---:|"]
    order = sorted(lane_rows, key=lambda k: (k is None, -lane_rows[k], k or ""))
    for k in order:
        name = link(k, lanes.get(k)) if k else "Leads (filed in no lane)"
        out.append(f"| {name} | {num(lane_rows[k])} | {num(lane_pub[k])} | {num(lane_rows[k] - lane_pub[k])} |")
    if sum(lane_rows.values()) != total:
        sys.exit("lane counts do not sum to the row count")
    out += [f"| Total | {num(total)} | {num(len(pub))} | {num(total - len(pub))} |", ""]

    ranked = sorted(by_company, key=lambda c: (-by_company[c], c.casefold(), c))
    # Every company tied with the last one shown is shown too, so the cut never drops a tie.
    top = [c for c in ranked if by_company[c] >= by_company[ranked[min(TOP, len(ranked)) - 1]]]
    out += [f"## The {len(top)} companies with the most rows", "",
            f"Ordered by rows, then by name. First and latest are the earliest and newest publisher's date "
            f"among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.", "",
            "| Company | Rows | With a publisher's date | First | Latest |", "|---|---:|---:|---|---|"]
    for c in top:
        ds = sorted(r["published_date"] for r in pub if r["company"] == c)
        come = sorted(r["published_date"] for r in pub if r["company"] == c and not ahead(r, today))
        first, last = (come[0], come[-1]) if come else ("none", "none")
        out.append(f"| {link(c, companies.get(c))} | {num(by_company[c])} | {num(len(ds))} | {first} | {last} |")
    out.append("")

    by_week = Counter(iso_week(row_day(r)) for r in rows)
    pub_week = Counter(iso_week(row_day(r)) for r in pub)
    weeks = [monday - datetime.timedelta(weeks=i) for i in range(8)]
    out += ["## Rows per week, the 8 newest ISO weeks", "",
            "A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, "
            "or its publisher's date where no edition did, as the record's own week pages count it. The newest week "
            "is the one holding the newest listed date.",
            "",
            "| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |",
            "|---|---|---:|---:|---:|"]
    for m in weeks:
        w = iso_week(m.isoformat())
        mark = " (in progress)" if m <= today <= m + datetime.timedelta(days=6) else ""
        out.append(f"| {link(w, hub(f'{BASE}week/{w}/'))}{mark} | {m.isoformat()} to "
                   f"{(m + datetime.timedelta(days=6)).isoformat()} | {num(by_week[w])} | {num(pub_week[w])} | "
                   f"{num(by_week[w] - pub_week[w])} |")
    out.append("")

    by_month = Counter(row_day(r)[:7] for r in rows)
    month_pub = Counter(row_day(r)[:7] for r in pub)
    out += ["## Rows per month", "", "A row counts in the month of its listed date, as above.", "",
            "| Month | Rows | With a publisher's date | Placed by their edition |", "|---|---:|---:|---:|"]
    for m in sorted(by_month, reverse=True):
        label = f"{datetime.date.fromisoformat(m + '-01'):%B %Y}"
        out.append(f"| {link(label, hub(f'{BASE}month/{m}/'))} | {num(by_month[m])} | {num(month_pub[m])} | "
                   f"{num(by_month[m] - month_pub[m])} |")
    if sum(by_month.values()) != total:
        sys.exit("month counts do not sum to the row count")
    out += [f"| Total | {num(total)} | {num(len(pub))} | {num(total - len(pub))} |", ""]

    latest = sorted(rows, key=lambda r: (added_et(r), r["row_key"]), reverse=True)[:10]
    out += [f"## The {len(latest)} rows added most recently", "",
            "Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.", "",
            "| Added (ET) | Company | Row | Source |", "|---|---|---|---|"]
    for r in latest:
        out.append(f"| {added_et(r).date().isoformat()} | {link(r['company'], companies.get(r['company']))} | "
                   f"{link(r['subject'], r['record_url'])} | {link(r['source'], r['source_url'])} |")
    out.append("")

    out += ["## Files", "",
            "- `data.csv`: the record, one line per row",
            "- `data.json`: the same rows with this metadata",
            "- `CITATION.cff`: how to cite the record", *files_lines(paged), "",
            f"Both data files are copied daily from {url}data.csv and {url}data.json, unchanged.", "",
            "## Data dictionary", "",
            "Each field, in the order of `data.csv`'s header, with the number of rows where it is not empty.", "",
            "| Field | Rows with a value | What it holds |", "|---|---:|---|"]
    for e in d["dictionary"]:
        filled = sum(1 for r in rows if r.get(e["name"]) not in (None, "", []))
        out.append(f"| `{e['name']}` | {num(filled)} | {cell(e['description'])} |")
    lic = d["license"]
    out += ["", "## Cite this", "",
            "`CITATION.cff` in this repository gives the record's title, author, license and URL.", "",
            "## License", "",
            f"[{lic['name']}]({lic['url']}). Attribution: {lic['attribution']}", ""]
    text = "\n".join(out)
    # Every #anchor the README links must be one of its own plain headings, slugged the way GitHub slugs them.
    slugs = {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")
             for h in re.findall(r"^#+ ([^\[\n]+)$", text, flags=re.M)}
    missing = sorted(set(re.findall(r"\]\(#([^)]+)\)", text)) - slugs)
    if missing:
        sys.exit(f"README links #{', #'.join(missing)}, a heading it does not have")
    if "\u2014" in text or "\u2013" in text:
        sys.exit("README would carry an em dash or an en dash")
    check_ahead(text, rows, today, "README")
    return text


def citation(d):
    site = re.match(r"https://[^/]+/", d["url"]).group(0)
    q = json.dumps
    return "\n".join([
        "cff-version: 1.2.0",
        f"message: {q('If you use this dataset, please cite it as below.')}",
        "type: dataset",
        f"title: {q(d['name'])}",
        f"abstract: {q(d['description'])}",
        "authors:",
        f"  - name: {q(d['publisher'])}",
        f"    website: {q(site)}",
        f"license: {SPDX[d['license']['name']]}",
        f"url: {q(d['url'])}",
        f"repository-code: {q(REPO)}",
        "",
    ])


def check_csv(raw, d):
    table = list(csv.reader(io.StringIO(raw.decode("utf-8"))))
    if not table or table[0] != d["fields"]:
        sys.exit("data.csv header does not match data.json fields")
    if len(table) - 1 != d["count"]:
        sys.exit(f"data.csv has {len(table) - 1} rows, data.json says {d['count']}")


def snapshot(site, models):
    raw_json, h_json, u_json = get("data.json")
    raw_csv, h_csv, u_csv = get("data.csv")
    d = json.loads(raw_json.decode("utf-8"))
    # One read of the clock and one d for the README and the pages, so they name one day and count one set of rows.
    # Read here, before validate: at midnight in New York a label and the clock can disagree for a moment, and
    # main()'s second snapshot then reads a fresh clock with its fresh pair.
    today = datetime.datetime.now(ET).date()
    validate(d, today)
    made, left = pages(d["rows"], site[0], site[2], today, models)
    text = readme(d, {"data.json": (h_json, u_json), "data.csv": (h_csv, u_csv)}, today, made, *site).encode("utf-8")
    check_csv(raw_csv, d)
    return d, raw_json, raw_csv, text, made, left


def main():
    site = hubs() + (mcp_tools(), latest_release(), default_ua_refused(), other_ways(), add_steps())
    models = model_hubs(site[0])
    # A row can land between the two fetches; one fresh pair settles it.
    try:
        d, raw_json, raw_csv, text, made, left = snapshot(site, models)
    except SystemExit:
        d, raw_json, raw_csv, text, made, left = snapshot(site, models)
    outputs = (("data.json", raw_json), ("data.csv", raw_csv), ("README.md", text),
               ("CITATION.cff", citation(d).encode("utf-8")))
    for name, data in outputs:
        with open(name, "wb") as f:
            f.write(data)
    write_pages(made)
    missing = [BASE + p for p, _ in INDEXES if BASE + p not in site[0]]
    print(f"{d['count']} rows; sitemap lacks: {', '.join(missing) or 'no index'}")
    count = lambda folder: sum(1 for p in made if p.startswith(folder) and not p.endswith("/README.md"))
    # Counted off the sitemap itself, not off the model index read above, so a model page with none here is named.
    paged = set(re.findall(r"\]\((" + re.escape(BASE) + r"model/[0-9a-f]{12}/[^)?]+/)\?k=repo\)",
                           made.get("models/README.md", "")))
    unpaged = sorted(u for u in site[0] if MODEL.fullmatch(u) and u not in paged)
    gap = "none here for: " + ", ".join(unpaged) if unpaged else "each has one here"
    print(f"{count('weeks/')} week pages, {count('months/')} month pages, {count('companies/')} company pages, "
          f"{count('models/')} model pages of the "
          f"{len(paged) + len(unpaged)} the record's sitemap lists ({gap}); left out of them for a dash in their "
          f"text: {', '.join(left) or 'no row'}")


if __name__ == "__main__":
    sys.exit(selftest()) if "--selftest" in sys.argv[1:] else main()

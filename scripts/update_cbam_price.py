"""Update the CBAM certificate prices embedded in index.html.

Reads the price table on the European Commission's CBAM certificate price page
and rewrites the CBAM_PRICES block between the markers in index.html. Exits
non-zero if the page cannot be read or no price can be parsed, so the workflow
run fails visibly instead of silently keeping stale data.
"""
import datetime
import html.parser
import json
import os
import re
import sys
import urllib.request

URL = os.environ.get("CBAM_PRICE_URL") or "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/price-cbam-certificates_en"
START, END = "/*CBAM_PRICES_START*/", "/*CBAM_PRICES_END*/"


class Tables(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.row, self.cell = [], None, None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
        elif tag == "tr" and self.tables:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(re.sub(r"\s+", " ", "".join(self.cell)).strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            if self.row:
                self.tables[-1].append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


def parse_prices(page):
    p = Tables()
    p.feed(page)
    found = []
    for table in p.tables:
        if not table or not any("price" in c.lower() for c in table[0]):
            continue
        for row in table[1:]:
            if len(row) < 2:
                continue
            m = re.fullmatch(r"€?\s*(\d{1,3}(?:[.,]\d{1,4})?)\s*€?", row[-1])
            if not m:
                continue  # price not yet published
            price = float(m.group(1).replace(",", "."))
            if not 10 <= price <= 500:
                sys.exit(f"Implausible price {price} in row {row}")
            found.append({"period": row[0], "published": row[1] if len(row) > 2 else "", "price": price})
    return found


def main(path):
    req = urllib.request.Request(URL, headers={"User-Agent": "cbam-price-updater"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    scraped = parse_prices(page)
    if not scraped:
        sys.exit("No CBAM certificate prices found on the Commission page; its layout may have changed.")

    text = open(path, encoding="utf-8").read()
    i, j = text.index(START) + len(START), text.index(END)
    block = text[i:j]
    current = json.loads(block[block.index("{"):block.rindex("}") + 1])

    merged = {e["period"]: e for e in current["list"]}
    for e in scraped:
        merged[e["period"]] = e
    # keep the Commission's order, then anything older that it no longer lists
    order = [e["period"] for e in current["list"] if e["period"] not in {s["period"] for s in scraped}]
    order += [e["period"] for e in scraped]
    new_list = [merged[k] for k in order]

    if new_list == current["list"]:
        print("No change:", json.dumps(scraped, ensure_ascii=False))
        return
    new = {"updated": datetime.date.today().isoformat(), "list": new_list}
    text = text[:i] + "const CBAM_PRICES=" + json.dumps(new, ensure_ascii=False, separators=(",", ":")) + ";" + text[j:]
    open(path, "w", encoding="utf-8").write(text)
    print("Updated:", json.dumps(new_list[-1], ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "index.html")

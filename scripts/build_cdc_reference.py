"""Create two reference files from the official NHANES (CDC) codebooks:

  data/reference/cdc_special_codes.csv        codes that mean "no answer/measurement", per column and per cycle
  data/reference/cdc_variable_dictionary.csv  meaning of each column according to CDC

Both files are already included, so this script is only needed to recreate them:

    python build_cdc_reference.py <html_cache_folder> <output_folder>

Pages that are not yet in the cache folder are downloaded from the CDC website.
"""
import csv, html, os, re, sys, urllib.request

CYCLES = {"E": "2007", "F": "2009", "G": "2011", "H": "2013", "I": "2015", "J": "2017"}
COMPONENTS = ["ALQ", "BIOPRO", "BMX", "BPQ", "BPX", "DEMO", "DIQ", "HDL", "KIQ_U", "MCQ", "PAQ", "SMQ"]
URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.htm"

# Only these descriptions mean "no answer". A description such as
# "Skin (don't know what kind)" is a valid answer, so the match must be exact.
NO_ANSWER = {"refused", "don't know", "don't know/not sure"}
# In the blood pressure files (BPX), "Could not obtain" is a numeric code, 8 or 888, in a measurement column.
# In the anthropometry files (BMX), the same description is the content of a comment column, so it is not cleaned.
NOT_MEASURED = {"BPX": {"could not obtain"}}


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def fetch(name, year, folder):
    html_path = os.path.join(folder, name + ".htm")
    if not os.path.exists(html_path):
        request_ = urllib.request.Request(URL.format(year=year, name=name), headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request_, timeout=120) as r, open(html_path, "wb") as f:
            f.write(r.read())
    with open(html_path, encoding="utf-8", errors="replace") as f:
        return f.read()


def parse_codebook(text_):
    """Yield (column name, description, code rows) for every variable in one codebook."""
    marks = [m.start() for m in re.finditer(r'<h3 class="vartitle"', text_)] + [len(text_)]
    for a, b in zip(marks, marks[1:]):
        s = text_[a:b]
        info_ = {clean(k).rstrip(": "): clean(v)
               for k, v in re.findall(r"<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>", s, re.S)}
        rows = [[clean(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
                 for r in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S)]
        yield info_.get("Variable Name", "").upper(), info_, [r for r in rows if len(r) >= 3]


def main(folder_html, output_folder):
    os.makedirs(folder_html, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)
    code, dictionary = [], {}
    for component in COMPONENTS:
        for cycle, year in CYCLES.items():
            name = f"{component}_{cycle}"
            source = URL.format(year=year, name=name)
            count = 0
            for column, info_, rows in parse_codebook(fetch(name, year, folder_html)):
                if not column or column == "SEQN":
                    continue
                count += 1
                previous = dictionary.get(column, {"cycle": ""})
                dictionary[column] = {"column": column, "label_cdc": info_.get("SAS Label", ""), "component": component,
                                "cycle": previous["cycle"] + cycle, "source": source}
                removed = NO_ANSWER | NOT_MEASURED.get(component, set())
                for r in rows:
                    if r[1].lower().replace("\u2019", "'") in removed:
                        code.append({"column": column, "cycle": cycle, "code": r[0], "meaning": r[1],
                                     "count_in_codebook": r[2], "source": source})
            if count == 0:
                raise SystemExit(f"No variables could be read from {name}. Check the page: {source}")
    for file_name, contents in (("cdc_special_codes.csv", sorted(code, key=lambda r: (r["column"], r["cycle"], float(r["code"])))),
                        ("cdc_variable_dictionary.csv", [dictionary[k] for k in sorted(dictionary)])):
        with open(os.path.join(output_folder, file_name), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(contents[0]))
            w.writeheader()
            w.writerows(contents)
        print(f"{file_name}: {len(contents)} rows")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])

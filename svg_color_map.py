"""SVG 파일의 리터럴 색상을 나열하거나 치환. / List or replace literal colors in SVG files."""

import argparse
import re
from collections import Counter

COLOR = re.compile(r"(?i)(?<![\w-])#(?:[0-9a-f]{3}|[0-9a-f]{6}|[0-9a-f]{8})(?![0-9a-f])")

def colors(text):
    return Counter(match.group(0).lower() for match in COLOR.finditer(text))

def replace_colors(text, mapping):
    lookup = {key.lower(): value for key, value in mapping.items()}
    return COLOR.sub(lambda match: lookup.get(match.group(0).lower(), match.group(0)), text)

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--replace", action="append", default=[])
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    text = open(args.file, encoding="utf-8").read()
    if args.replace:
        mapping = dict(item.split("=", 1) for item in args.replace)
        changed = replace_colors(text, mapping)
        if args.output:
            open(args.output, "w", encoding="utf-8").write(changed)
        else:
            print(changed, end="")
    else:
        for color, count in sorted(colors(text).items()):
            print(f"{color}\t{count}")

if __name__ == "__main__":
    main()

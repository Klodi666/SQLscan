#!/usr/bin/env python3

import os
import re
import sys

BANNER = r"""
========================================
        DORK TOOLKIT - Enhanced
========================================
1. Convert dorks to site: format
2. Extract URLs from file
3. Extract / Generate URLs based on dorks  ← NEW
4. Exit
========================================
"""

# ---------- FILE HANDLING ----------
def load_file(path):
    if not os.path.exists(path):
        print(f"[!] File not found: {path}")
        return None

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]


def save_file(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            for line in data:
                f.write(line + "\n")
        print(f"[+] Saved {len(data)} results to {path}")
    except Exception as e:
        print(f"[!] Error saving file: {e}")


# ---------- OPTION 1: Convert dorks to site: format ----------
def convert_dorks():
    input_path = input("[?] Enter dorks file path: ").strip()
    site = input("[?] Enter target site (example.com) or press Enter for all: ").strip()
    output_path = input("[?] Enter output file path: ").strip()

    dorks = load_file(input_path)
    if not dorks:
        return

    results = []
    prefix = f"site:{site} " if site else ""

    for dork in dorks:
        results.append(f"{prefix}{dork}")

    save_file(output_path, results)


# ---------- OPTION 2: Extract URLs from any file ----------
def extract_urls():
    input_path = input("[?] Enter file path: ").strip()
    output_path = input("[?] Enter output file path: ").strip()

    lines = load_file(input_path)
    if not lines:
        return

    url_pattern = re.compile(r'https?://[^\s"\'<>]+')
    urls = set()

    for line in lines:
        matches = url_pattern.findall(line)
        for url in matches:
            urls.add(url.strip())

    save_file(output_path, sorted(urls))


# ---------- OPTION 3: NEW - Generate search queries based on dorks ----------
def dork_to_search_queries():
    print("\n[INFO] This option generates ready-to-search Google queries from your dorks.")
    print("       Example dork line: inurl:id= intext:\"SQL syntax error\"")

    dorks_path = input("[?] Enter dorks file path: ").strip()
    site = input("[?] Enter target site (example.com) or press Enter for global search: ").strip()
    output_path = input("[?] Enter output file path (e.g. google_queries.txt): ").strip()

    dorks = load_file(dorks_path)
    if not dorks:
        return

    results = []
    prefix = f"site:{site} " if site else ""

    for dork in dorks:
        # Clean and combine
        clean_dork = dork.strip()
        if clean_dork:
            full_query = f"{prefix}{clean_dork}"
            results.append(full_query)

    if results:
        save_file(output_path, results)
        print("\n[+] Generated queries are ready to paste into Google (or Google Dork tools).")
        print("    Tip: You can now use these queries to find potential vulnerable sites.")
    else:
        print("[!] No valid dorks found.")


# ---------- MAIN MENU ----------
def main():
    while True:
        print(BANNER)
        choice = input("[?] Select option (1-4): ").strip()

        if choice == "1":
            convert_dorks()
        elif choice == "2":
            extract_urls()
        elif choice == "3":
            dork_to_search_queries()
        elif choice == "4":
            print("Exiting... Goodbye!")
            sys.exit(0)
        else:
            print("[!] Invalid option. Please choose 1-4.")

        print("\n" + "-" * 50)


if __name__ == "__main__":
    print("Dork Toolkit started...")
    main()
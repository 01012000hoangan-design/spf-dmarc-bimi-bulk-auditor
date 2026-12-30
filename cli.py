"""Zero-dependency SPF 10-lookup, DMARC, MTA-STS & BIMI CLI."""
import json, sys, urllib.parse, urllib.request

def main() -> int:
    domain = (sys.argv[1] if len(sys.argv) > 1 else "cloudflare.com").strip()
    url = f"https://email-deliverability-dns-mcp.autofactory-radar.workers.dev/v1/audit?domain={urllib.parse.quote(domain)}"
    req = urllib.request.Request(url, headers={"User-Agent": "spf-dmarc-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0 if data.get("domain") else 1

if __name__ == "__main__":
    raise SystemExit(main())

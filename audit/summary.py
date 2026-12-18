import json, sys, pathlib

d = pathlib.Path(sys.argv[1])

def load(name):
    try:
        return json.loads((d / name).read_text())
    except (OSError, ValueError):
        sys.exit(f"звіт {name} відсутній або пошкоджений")

b, s, pa, sb, gl = (load(n) for n in ("bandit.json", "semgrep.json", "pip-audit.json", "sbom.json", "gitleaks.json"))
print("bandit   :", len(b["results"]))
print("semgrep  :", len(s["results"]))
print("pip-audit:", sum(len(x.get("vulns", [])) for x in pa.get("dependencies", [])))
print("sbom     :", len(sb.get("components", [])))
print("gitleaks :", len(gl))

#!/usr/bin/env python3
"""Pulso LATAM: two public aggregate pages, no individual studio/game rows.

Default: print a candidate to stdout, NO writes. --write atomically replaces the
one JSON only after both pages and all totals validate. --check validates current
published-format JSON without network. --self-test exercises failures locally.
Run weekly in the existing official Gamedev publication job, then review/deploy
using the normal gate. This script never pushes or deploys.
"""
import argparse
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time

OUT = Path(__file__).resolve().parents[1] / "data" / "pulso-latam.json"
ANNUAL = "https://devuego.lat/ano"
THERMO = "https://devuego.lat/termometro-estudios"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def parse_annual(body):
    body = html.unescape(body)
    rows = re.findall(r'class="cg-kpi-num">\s*([\d.,]+)\s*</span>\s*<span class="cg-kpi-texto">\s*([^<]+)',body)
    def one(label):
        hits = [(value, year) for value, title in rows for year in re.findall(r"^"+re.escape(label)+r" (20\d\d)$",title.strip())]
        require(len(hits)==1, f"annual metric missing or duplicated: {label}")
        value, year = hits[0]
        return int(re.sub(r"[.,]","",value)), int(year)
    total,y = one("Total juegos publicados en")
    first,fy = one("Primer lanzamiento en")
    ports,py = one("Ports / versiones en")
    require(y==fy==py and total==first+ports,"annual year or sum differs")
    return y,{"total":total,"first":first,"ports":ports,"source":ANNUAL}

def parse_thermo(body):
    body = html.unescape(body)
    def one(pattern,label):
        hits = re.findall(pattern,body)
        require(len(hits)==1,f"thermometer metric missing or duplicated: {label}")
        return int(re.sub(r"[.,]","",hits[0]))
    result = {k:one(r'nivel='+code+r'#listadotermometro"[^>]*><strong>\s*([\d.,]+)\s*</strong>',k)
              for k,code in [("solid","maxima"),("stable","moderada"),("weak","silenciosa"),("none","archivo")]}
    result["total"] = one(r'Estudios en activo\s*<span class="fj-num">\s*([\d.,]+)\s*</span>',"total")
    require(result["total"]>0 and result["total"]==sum(result[k] for k in ("solid","stable","weak","none")),"thermometer sum differs")
    result["source"]=THERMO
    return result

def validate(d, now=None):
    now=now or datetime.now(timezone.utc)
    require(d.get("schema")==1 and type(d.get("year")) is int and 2020<=d["year"]<=now.year+1,"invalid schema/year")
    stamp=datetime.fromisoformat(d["checked_at"].replace("Z","+00:00"))
    require(stamp.tzinfo is not None and stamp<=now,"invalid observation time")
    a,s=d["annual"],d["studios"]
    require(a["source"]==ANNUAL and s["source"]==THERMO,"unexpected source")
    vals=[a[k] for k in ("total","first","ports")]+[s[k] for k in ("total","solid","stable","weak","none")]
    require(all(type(v) is int and 0<=v<10_000_000 for v in vals),"invalid numeric domain")
    require(a["total"]==a["first"]+a["ports"],"annual sum mismatch")
    require(s["total"]>0 and s["total"]==s["solid"]+s["stable"]+s["weak"]+s["none"],"studio sum mismatch")
    return d

def fetch(url):
    require(url in (ANNUAL,THERMO),"unapproved URL")
    # Fixed public pages only; timeout; no cookies, credentials, proxies or retry.
    proc=subprocess.run(["curl","-fSL","--max-time","25","--max-filesize","3000000",
        "--user-agent","GameIndustryResources-Pulso/1.0 (weekly public aggregate; contact jorgesuarez.com.mx)",url],
        check=True,capture_output=True,timeout=30)
    require(len(proc.stdout)<3_000_000,"response too large")
    return proc.stdout.decode("utf-8","replace")

def collect():
    y,a=parse_annual(fetch(ANNUAL))
    time.sleep(5) # Site's published robots.txt Crawl-delay.
    s=parse_thermo(fetch(THERMO))
    return validate({"schema":1,"checked_at":datetime.now(timezone.utc).isoformat().replace("+00:00","Z"),
                     "year":y,"annual":a,"studios":s})

def write_atomic(d):
    fd,name=tempfile.mkstemp(prefix=".pulso-",suffix=".json",dir=OUT.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            json.dump(d,f,ensure_ascii=False,indent=2); f.write("\n"); f.flush(); os.fsync(f.fileno())
        os.replace(name,OUT)
    finally:
        if os.path.exists(name): os.unlink(name)

def self_test():
    a=''.join(f'<span class="cg-kpi-num">{n}</span><span class="cg-kpi-texto">{t} en 2026</span>' for n,t in [(284,"Total juegos publicados"),(253,"Primer lanzamiento"),(31,"Ports / versiones")])
    s=''.join(f'<a href="/termometro-estudios/?nivel={k}#listadotermometro"><strong>{n}</strong></a>' for k,n in [("maxima",316),("moderada",55),("silenciosa",126),("archivo",588)])+'Estudios en activo <span class="fj-num">1085</span>'
    assert parse_annual(a)[0]==2026 and parse_annual(a)[1]["total"]==284
    assert parse_thermo(s)["total"]==1085
    for func,bad in [(parse_annual,a.replace(">31<",">32<")),(parse_annual,a.replace("Primer lanzamiento","otro")),(parse_thermo,s.replace(">588<",">0<")),(parse_thermo,"<html>Access denied</html>")]:
        try: func(bad)
        except ValueError: continue
        raise AssertionError("invalid input passed")
    print("6/6 parser cases passed")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument("--write",action="store_true")
    g.add_argument("--check",action="store_true")
    g.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    if args.self_test: self_test()
    elif args.check: print(json.dumps(validate(json.loads(OUT.read_text(encoding="utf-8"))),ensure_ascii=False,indent=2))
    else:
        try:
            d=collect()
            if args.write: write_atomic(d)
            print(json.dumps(d,ensure_ascii=False,indent=2))
        except (ValueError,KeyError,subprocess.SubprocessError,OSError) as err:
            raise SystemExit("Pulso not refreshed; previous snapshot preserved: "+str(err))

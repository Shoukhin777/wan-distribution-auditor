# Created and owned by Shoukhin.
"""Exact weighted-share comparison for observed WAN traffic."""
import argparse,json
from fractions import Fraction

def integer(x,lo,hi):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def q(x):return {"numerator":x.numerator,"denominator":x.denominator} if x is not None else None
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    lanes=d.get("lanes")
    if not isinstance(lanes,list) or not 1<=len(lanes)<=10000:raise ValueError("invalid lanes")
    limit=integer(d.get("max_deviation_basis_points",500),0,10000)
    seen=set();items=[]
    for x in lanes:
        if not isinstance(x,dict):raise ValueError("invalid lane")
        i=x.get("id")
        if not isinstance(i,str) or not i.strip() or len(i)>128 or i in seen:raise ValueError("invalid lane ID")
        seen.add(i);items.append((i,integer(x.get("weight"),1,10**12),integer(x.get("bytes"),0,2**63-1)))
    total=sum(n for _,_,n in items);weights=sum(w for _,w,_ in items)
    rows=[]
    for i,w,n in sorted(items):
        expected=Fraction(w,weights);actual=Fraction(n,total) if total else None
        delta=(actual-expected)*10000 if total else None
        rows.append({"id":i,"bytes":n,"expected_share":q(expected),"observed_share":q(actual),
                     "deviation_basis_points":q(delta),"within_tolerance":abs(delta)<=limit if delta is not None else None})
    return {"total_bytes":total,"max_deviation_basis_points":limit,"lanes":rows,
            "passed":bool(total) and all(x["within_tolerance"] for x in rows)}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2));return 0 if r["passed"] else 1
    except (OSError,ValueError):p.error("invalid traffic distribution")
if __name__=="__main__":raise SystemExit(main())

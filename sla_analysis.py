import argparse
def breach(actual: float,target: float) -> float:
    if min(actual,target)<0: raise ValueError("Duration must be non-negative")
    return max(0,actual-target)
def summarize(tickets):
    values=[breach(a,t) for a,t in tickets]
    return {"tickets":len(values),"breaches":sum(v>0 for v in values),"breach_minutes":sum(values),"compliance_pct":100*sum(v==0 for v in values)/len(values) if values else None}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("actual",type=float);p.add_argument("target",type=float)
    a=p.parse_args();print(summarize([(a.actual,a.target)]))
if __name__=="__main__": main()

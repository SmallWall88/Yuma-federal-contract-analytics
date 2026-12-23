import argparse,json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(output):
    plt.tight_layout(); plt.savefig(output/"analysis.png",dpi=150); plt.close()
import zipfile,io
from decimal import Decimal
from collections import defaultdict
COLS=["contract_transaction_unique_key","contract_award_unique_key","action_date_fiscal_year","prime_award_transaction_place_of_performance_county_fips_code","primary_place_of_performance_county_name","federal_action_obligation"]
def analyze(archive):
    source_rows=0; matching=0; duplicates=0; seen={}; totals=defaultdict(Decimal); counts=defaultdict(int); awards=defaultdict(set); negative=defaultdict(int); missing=0
    with zipfile.ZipFile(archive) as outer, zipfile.ZipFile(io.BytesIO(outer.read("Fall Semester 2025/CIS-260BI Final Assignment.zip"))) as z:
        names=[n for n in z.namelist() if n.endswith(".csv")]
        for name in names:
            with z.open(name) as f:
                for d in pd.read_csv(f,usecols=COLS,dtype=str,keep_default_na=False,chunksize=25000):
                    source_rows+=len(d)
                    d=d[(d[COLS[3]].str.strip().str.zfill(5)=="04027") & d[COLS[2]].isin([str(i) for i in range(2020,2025)])]
                    for tx,award,year,fips,county,obligation in d[COLS].itertuples(index=False,name=None):
                        matching+=1
                        if not tx or not award: raise ValueError("missing matching key")
                        val=Decimal(obligation) if obligation else None
                        signature=(award,year,val)
                        if tx in seen:
                            if seen[tx]!=signature: raise ValueError("conflicting transaction")
                            duplicates+=1;continue
                        seen[tx]=signature
                        counts[year]+=1;awards[year].add(award)
                        if val is None: missing+=1;continue
                        totals[year]+=val;negative[year]+=val<0
    return {"archive_csv_count":len(names),"all_export_rows":source_rows,"matching_rows":matching,"duplicate_matching_transactions":duplicates,"missing_obligations":missing,"unique_matching_transactions":len(seen),"net_action_obligations_usd":str(sum(totals.values()).quantize(Decimal("0.01"))),"by_fiscal_year":{y:{"transactions":counts[y],"distinct_awards_within_year":len(awards[y]),"negative_obligation_transactions":negative[y],"net_action_obligations_usd":str(totals[y].quantize(Decimal("0.01")))} for y in sorted(counts)}}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--archive",required=True);p.add_argument("--output",default="outputs");a=p.parse_args()
    out=Path(a.output);out.mkdir(exist_ok=True);s=analyze(a.archive)
    (out/"summary.json").write_text(json.dumps(s,indent=2),encoding="utf-8")
    pd.Series({y:float(v["net_action_obligations_usd"])/1e6 for y,v in s["by_fiscal_year"].items()}).plot.bar(color="#287b8e",title="Yuma County net contract action obligations")
    plt.ylabel("USD millions");plt.xticks(rotation=0);save(out);print(json.dumps(s,indent=2))

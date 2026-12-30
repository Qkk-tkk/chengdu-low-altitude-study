"""Cross-check the MATLAB ledger and export a grid including energy shocks."""
from pathlib import Path
import csv
from math import ceil,isclose
from itertools import product

def main():
    with open("annual.csv") as f:
        a = {r["item"]:float(r["amount_wan"]) for r in csv.DictReader(f)}
    ticket = a["tourism"]+a["commute"]
    other = sum(a[k] for k in ("payroll","depreciation","lease_insurance","maintenance_airspace"))
    def profit(price,load,energy):
        return ticket*price*load+a["ancillary"]-a["energy"]*energy-other
    assert isclose(profit(1,1,1),25.2)
    routes = list(csv.DictReader(Path("routes.csv").open()))
    assert [ceil(float(r["cost_yuan"])/float(r["ticket_yuan"])) for r in routes] == [4,4,4,4,4,5]
    with open("sensitivity.csv","w",newline="") as f:
        w = csv.writer(f)
        w.writerow(["price_multiplier","passenger_multiplier","energy_multiplier","annual_profit_wan"])
        for p,v,e in product((.8,.9,1,1.1,1.2),(.8,.9,1,1.1,1.2),(.8,1,1.2)):
            w.writerow([p,v,e,round(profit(p,v,e),3)])
    print("Base",profit(1,1,1),"combined shock",profit(.9,.9,1.2))
if __name__=="__main__":
    main()

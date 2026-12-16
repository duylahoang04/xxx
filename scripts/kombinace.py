"""Generátor kombinací nástrojů R × L × T × C × X (viz knihovna/v6-kombinace.md).
Vypíše knihovna/kombinace.csv. Pravidla kompatibility jsou níže; vše ostatní je povoleno.
"""
import csv, itertools, pathlib

R = ["R0","R1","R2","R3","R4","R5","R6","R7","R8","R9","R10","R11","R12","R13","R14"]
L = ["L1","L2","L3","L4","L5","L6","L7","L8","L9","L10","L11"]
T = {"T1":"F","T2":"F","T3":"F","T4":"K","T5":"F","T6":"F","T7":"K","T8":"F"}
C = ["C1","C2","C3","C4","C5"]
X = ["X1","X2","X3","X4"]
DERIBIT = {"R1","R2","R3","R4","R12","L11"}
AGGTRADES = {"T7"}

def povoleno(r, l, t, c, x):
    smer = T[t]
    if smer == "K" and x == "X1": return False          # pokračování nemá cíl VWAP/POC
    if smer == "K" and r in {"R3","R14"}: return False    # průraz v klidném režimu protiřečí zdroji
    if smer == "F" and r in {"R4","R13"}: return False    # fade v trendovém režimu protiřečí zdroji
    if l == "L9" and smer == "F": return False           # LVN = rychlý průchod, ne odraz
    if t == "T8" and r != "R0": return False             # kontrolní skupina jen bez filtru
    if l == "L6" and c in {"C3","C4"}: return False      # IB existuje až po otevření NY
    return True

rows = []
for i,(r,l,t,c,x) in enumerate(k for k in itertools.product(R,L,T,C,X) if povoleno(*k)):
    data = "deribit" if ({r,l} & DERIBIT) else ("aggtrades" if t in AGGTRADES else "binance_1m")
    rows.append({"id":f"K{i+1:05d}","rezim":r,"uroven":l,"spoust":t,"smer":T[t],"cas":c,"vystup":x,"data":data})
out = pathlib.Path(__file__).resolve().parent.parent/"knihovna"/"kombinace.csv"
with open(out,"w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), "kombinací;", dict(Counter(r["data"] for r in rows)))

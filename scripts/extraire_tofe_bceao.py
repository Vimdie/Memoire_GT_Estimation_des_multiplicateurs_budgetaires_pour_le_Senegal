"""Extrait le TOFE du Sénégal des bulletins T4 (2014-2025) de la BCEAO (texte pdftotext -layout).
Usage : python extraire_tofe_bceao.py dossier_txt sortie.csv"""
import re, sys, csv
COLS=["recettes","dons","depenses_prets_nets","dep_courantes","dep_capital","autres_dep","prets_nets","solde_engagement","solde_caisse"]
NUM=re.compile(r'-?\d{1,3}(?:,\d{3})*\.\d+|-?\d{1,3}(?:[ \u00a0]\d{3})*,\d+|-?\d+,\d+|\bnd\b')
def val(s):
    if s=="nd": return None
    s=s.replace(" ","").replace("\u00a0","")
    if re.search(r"\.\d+$",s): return float(s.replace(",",""))   # format anglais (bulletin 2021)
    return float(s.replace(",","."))
rows=[]
for y in range(2014,2026):
    t=open(f"{sys.argv[1]}/{y}.txt").read()
    m=None
    for m in re.finditer(r'S[ÉE]N[ÉE]GAL\s*-?\s*Tableaux?\s+des\s+op[ée]rations\s+financi',t,re.I): pass
    if not m: print(y,"TABLEAU INTROUVABLE"); continue
    bloc=t[m.end():]; bloc=bloc[:bloc.index("Sources")]
    an=None
    for l in bloc.splitlines():
        a=re.match(r'\s*(20\d\d)?\s*(?:\(\*\))?\s*(T[1-4])?\s*(?:\(\*\))?\s+(.*)$',l)
        if not a or not(a[1] or a[2]): continue
        if a[1]: an=int(a[1])
        v=NUM.findall(" "+a[3]+" ")
        if len(v) not in (8,9):
            if v: print(y,"ligne illisible:",l.strip())
            continue
        x=[val(n) for n in v]+[None]*(9-len(v))   # 8 valeurs : solde caisse laissé vide
        rows.append([f"T4_{y}",an,a[2] or "A"]+x)
with open(sys.argv[2],"w",newline="") as f:
    w=csv.writer(f); w.writerow(["bulletin","annee","periode"]+COLS); w.writerows(rows)

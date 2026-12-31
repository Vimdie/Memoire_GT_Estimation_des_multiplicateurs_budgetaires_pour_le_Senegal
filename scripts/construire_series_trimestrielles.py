"""Pour chaque trimestre : valeur du bulletin le plus récent (cumul depuis janvier), puis flux trimestriel = cumul - cumul précédent.
Aucune correction des valeurs sources : les anomalies sont signalées dans la colonne 'alerte'."""
import pandas as pd, numpy as np
d=pd.read_csv("ressources/TOFE_Senegal_BCEAO_brut_tous_millesimes.csv")
q=d[d.periode!="A"].assign(rang=lambda x:x.bulletin.str[3:].astype(int)*4+x.bulletin.str[1].astype(int)).sort_values("rang").drop_duplicates(["annee","periode"],keep="last").drop(columns="rang")
grille=pd.DataFrame([(a,f"T{t}") for a in range(2014,2026) for t in range(1,5)],columns=["annee","periode"])
q=grille.merge(q,how="left")
var=["recettes","dons","depenses_prets_nets","dep_courantes","dep_capital"]
alertes=[[] for _ in range(len(q))]
for i,r in q.iterrows():
    if pd.isna(r.recettes): alertes[i].append("trimestre absent")
for v in var:
    cum=q[v]
    flux=cum.where(q.periode=="T1",cum-cum.shift(1))
    q["flux_"+v]=flux.round(1)
    for i in q.index[flux<0]: alertes[i].append(f"flux négatif {v}")
ecart=q.recettes+q.dons-q.depenses_prets_nets-q.solde_engagement
for i in q.index[ecart.abs()>2]: alertes[i].append("solde incohérent")
q["alerte"]=["; ".join(a) for a in alertes]
q.to_csv("ressources/TOFE_Senegal_BCEAO_trimestriel_2014_2025_provisoire.csv",index=False)
print(q[["annee","periode","flux_recettes","flux_dep_courantes","flux_dep_capital","alerte"]].to_string(index=False))
print((q.alerte!="").sum(), q.recettes.notna().sum())

import pandas as pd
from pathlib import Path

# ---------------------------------------------------------------------------
# CAMINHOS
# ---------------------------------------------------------------------------
RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# 1. CARREGAMENTO
# ---------------------------------------------------------------------------
df_rh = pd.read_csv(RAW / "cloudflux_phishing_jan2027.csv")
df_juridico = pd.read_csv(RAW / "cloudflux_juridico_jan2027.csv")

df = pd.concat([df_rh, df_juridico], ignore_index=True)

# Checar valor original desses 4 no CSV bruto
print(df_rh[df_rh["nome"].isin(["Elisângela Rocha", "Cíntia Fonseca", "Jeferson Gomes", "Helenice Araújo"])][["nome", "presente_treinamento_dez"]])

# ---------------------------------------------------------------------------
# 2. CHECAGEM DE DUPLICADOS (por nome normalizado)
# ---------------------------------------------------------------------------
df["nome_normalizado"] = df["nome"].str.strip().str.lower()
duplicados = df[df.duplicated(subset="nome_normalizado", keep=False)]
if duplicados.empty:
    print("✓ Sem duplicados na planilha principal.")
else:
    print("⚠ Duplicados encontrados:")
    print(duplicados)

df = df.drop(columns=["nome_normalizado"])

# ---------------------------------------------------------------------------
# 3. PADRONIZAÇÃO DE DEPARTAMENTOS
# ---------------------------------------------------------------------------
mapa_depto = {
    "Comercial": "Comercial/Vendas",
    "Vendas":    "Comercial/Vendas",
}
df["departamento"] = df["departamento"].replace(mapa_depto)

# ---------------------------------------------------------------------------
# 4. TRATAMENTO DE BRANCOS — clicou_phishing_jan
#    IDs confirmados pelo Rafael (export bruto):
#    73, 74, 79, 87 → clicaram (Sim)
#    94 (Samuel Lopes) → abriu sem clicar (Não)
# ---------------------------------------------------------------------------
df.loc[df["id"].isin([73, 74, 79, 87]), "clicou_phishing_jan"] = "Sim"
df.loc[df["id"] == 94, "clicou_phishing_jan"] = "Não"

# ---------------------------------------------------------------------------
# 5. TRATAMENTO DA ATA DO TEAMS — presente_treinamento_dez
# ---------------------------------------------------------------------------
ata = pd.read_csv(RAW / "cloudflux_treinamento_dez2026_ata_export.csv",
                  on_bad_lines='skip')

ata["participant_name"] = ata["participant_name"].str.strip()
ata = ata[~ata["participant_id"].str.startswith("REC")]

ata["duration_minutes"] = pd.to_numeric(ata["duration_minutes"], errors="coerce").fillna(0)

presenca_ata = (
    ata.groupby("participant_name", as_index=False)["duration_minutes"]
    .sum()
    .rename(columns={"participant_name": "nome", "duration_minutes": "total_min"})
)

presenca_ata["presente_ata"] = presenca_ata["total_min"].apply(
    lambda x: "Sim" if x >= 15 else "Não"
)

df = df.merge(presenca_ata[["nome", "presente_ata"]], on="nome", how="left")

df["presente_treinamento_dez"] = df["presente_treinamento_dez"].fillna(df["presente_ata"])
df["presente_treinamento_dez"] = df["presente_treinamento_dez"].fillna("Sem registro")

df = df.drop(columns=["presente_ata"])

# Debug: quais nomes do Financeiro com "Não" estamos procurando?
nomes_nao = df[(df["departamento"] == "Financeiro") & (df["presente_treinamento_dez"] == "Não")]["nome"].tolist()
print("Nomes buscados:", nomes_nao)

# O que a ata tem desses nomes?
ata_limpa = ata[~ata["participant_id"].str.startswith("REC")].copy()
tempos = ata_limpa[ata_limpa["participant_name"].isin(nomes_nao)]
print(tempos[["participant_name", "duration_minutes"]])

# ---------------------------------------------------------------------------
# 6. CÁLCULO DAS TAXAS POR DEPARTAMENTO
# ---------------------------------------------------------------------------
def taxa(serie, valor):
    """Percentual de 'valor' em série, ignorando 'Sem registro' e NaN."""
    validos = serie.dropna()
    validos = validos[validos != "Sem registro"]
    if len(validos) == 0:
        return None
    return round((validos == valor).sum() / len(validos) * 100, 1)

resumo = (
    df.groupby("departamento")
    .agg(
        total=("id", "count"),
        taxa_clique=("clicou_phishing_jan",
                     lambda s: taxa(s, "Sim")),
        taxa_reporte=("reportou_phishing",
                      lambda s: taxa(s, "Sim")),
        taxa_presenca=("presente_treinamento_dez",
                       lambda s: taxa(s, "Sim")),
    )
    .reset_index()
    .sort_values("taxa_clique", ascending=False)
)

print("\n=== TAXAS POR DEPARTAMENTO ===")
print(resumo.to_string(index=False))

print(df[df["departamento"] == "Financeiro"]["presente_treinamento_dez"].value_counts())

# ---------------------------------------------------------------------------
# 7. EXPORTAÇÃO
# ---------------------------------------------------------------------------
df.to_csv(PROCESSED / "cloudflux_phishing_jan2027_limpo.csv", index=False)
resumo.to_csv(PROCESSED / "cloudflux_resumo_por_depto.csv", index=False)

print("\n✓ Arquivos salvos em data/processed/")
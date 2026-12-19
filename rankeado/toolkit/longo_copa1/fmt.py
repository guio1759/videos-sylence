from dados import V, Q
def fv(c, q):
    x = V[c][q]
    if q == "pop":
        return f"{x/1e9:.2f} bi".replace(".", ",") if x >= 1e9 else f"{x/1e6:.1f} mi".replace(".", ",")
    if q == "area": return f"{x/1e6:.2f} mi km²".replace(".", ",") if x >= 1e6 else f"{x:,.0f} km²".replace(",", ".")
    if q == "pib": return f"US$ {x/1e12:.2f} tri".replace(".", ",") if x >= 1e12 else f"US$ {x/1e9:.0f} bi"
    if q == "pibpc": return f"US$ {x:,.0f}".replace(",", ".")
    if q == "vida": return f"{x:.1f} anos".replace(".", ",")
    if q == "ouro": return f"{x:.0f} ouros"
    if q == "alto": return f"{x:,.0f} m".replace(",", ".")

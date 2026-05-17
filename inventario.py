print("=" * 65)
print("|" + "REPORTE DE INVENTARIO".center(63) + "|")
print("=" * 65)

inventario = [
    ["A001", "ROLLO CABLE UTP CAT6", 12,5],
    ["A002", "CINTA AISLANTE NEGRA", 20,8],
    ["A003", "CONECTOR ETHERNET CAT6",50,30],
    ["A004", "CABLE HDMI 12 METROS", 25,12],
    ["A005", "CABLE VGA 10 METROS", 5,10],
    ["A006", "ROLLO CABLE DE AUDIO", 30,15],
    ["A007", "JACK CAT6", 10,5],
    ["A008", "PATCH CORD 1 METRO CAT6",4,20],
    ["A009", "PASSPANEL DODLE", 5,8],
    ["A010", "ORGANIZADOR DE CABLES DOBLE", 15,4]
]
def CALCULAR_PEDIDO (STOCK_ACTUAL, STOCK_MINIMO):
    if STOCK_ACTUAL < STOCK_MINIMO:
        CANTIDAD_SOLICITADA = STOCK_MINIMO - STOCK_ACTUAL
    else:  
        CANTIDAD_SOLICITADA =0
    return CANTIDAD_SOLICITADA
print(f"|{'CODIGO':<6}   |{'NOMBRE':<28}    |{'CANTIDAD A SOLICITAR':<5}|")
 
print("=" * 65)

for articulo in inventario:
    CODIGO = articulo[0]
    NOMBRE = articulo[1]
    STOCK_ACTUAL = articulo[2]
    STOCK_MINIMO = articulo[3]
    CANTIDAD_SOLICITADA =CALCULAR_PEDIDO(STOCK_ACTUAL, STOCK_MINIMO)

    print(f"|{CODIGO:<6}   |{NOMBRE:<28}    |          {CANTIDAD_SOLICITADA:<5}     |")
print("=" * 65)
import requests

def convertir_precio(cobre):
    oro = cobre // 10000
    plata = (cobre % 10000) // 100
    cobre_resto = cobre % 100
    return f"{oro}g {plata}s {cobre_resto}c"



def get_precio(item_id):
    url = f"https://api.guildwars2.com/v2/commerce/prices/{item_id}"
    respuesta = requests.get(url)
    datos = respuesta.json()
    try:
        compra = datos['buys']['unit_price']
        venta = datos['sells']['unit_price']
    except KeyError:
        print("sucedio un key error con este item")
    return compra, venta

def print_precios(precios):
    compra, venta = precios
    print(f"Compra: {convertir_precio(compra)} | Venta: {convertir_precio(venta)}")


items = {
    "Glob of Ectoplasm": 24,
    "Mystic Coin": 19976,
    "Chunk of Ancient Ambergris": 96347,
    "Amalgamated Draconic Lodestone": 92687,
    "Supreme Rune of Holding": 83410,
}
def worth_it(item_id):
    es_negativo = 0
    valor_compra, valor_venta = get_precio(item_id)
    ganancia = valor_venta * 0.85 - valor_compra
    if ganancia <= 0:
        es_negativo += 1
        ganancia *= -1
    ganancia_en_moneda = convertir_precio(int(ganancia))
    if es_negativo == 1:
        print(f"Perdes {ganancia_en_moneda} Dinero.")
    else:
        print(f"Ganas {ganancia_en_moneda} Dinero.")
    

for nombre, item_id in items.items():
    print(f"{nombre}")
    print_precios(get_precio(item_id))
    worth_it(item_id)
    print()




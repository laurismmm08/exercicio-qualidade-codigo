import json

def processar_pedido(pedido_json):
    pedido = json.loads(pedido_json)
    # validar
    if not pedido.get("produto"):
        print("Erro: produto ausente")
        return
    if pedido["quantidade"] <= 0:
        print("Erro: quantidade inválida")
        return
    # calcular
    subtotal = pedido["preco"] * pedido["quantidade"]
    desconto = 0
    if pedido["quantidade"] > 10:
        desconto = subtotal * 0.1
    if pedido.get("cliente_vip"):
        desconto += subtotal * 0.05
    total = subtotal - desconto
    # salvar em arquivo
    with open("pedidos.txt", "a") as f:
        f.write(f'{pedido["produto"]},{total}\n')
    # enviar e-mail (simulado)
    print(f"E-mail enviado para {pedido['email']}: pedido R${total:.2f} confirmado")

processar_pedido('{"produto":"Notebook","quantidade":12,"preco":3000,"cliente_vip":true,"email":"laura@bem.com"}')
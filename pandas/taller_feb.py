product='T-shirt'
precioGlobal=29.99
cantidad_permitida=15
descuento=44.985
print(f'El tipo de dato de cantidad permitida: {type(cantidad_permitida)}')
def transformar_precio(precio):
    print(f'Ejecutando transformar_precio(precio)\nEl tipo de dato de precio: {type(precio)}') 
    precio_String=str(precio)
    print(f'El tipo de dato de precio: {type(precio_String)}')
    print(f'Transformed price is :{precio_String}')
    return precio_String

def precio_con_Descuento(precio, cantidad):
    precio_Final=float(precio*cantidad-descuento)
    precio_Final=round(precio_Final,3)
    return precio_Final

precio_Stringtransformado=transformar_precio(precio=precioGlobal)
precio_Final=precio_con_Descuento(precio=precioGlobal, cantidad=cantidad_permitida)
print('\n')
print(f'Product: {product}')
print(f'Price: {precioGlobal}')
print(f'Quantity available: {cantidad_permitida}')
print(f'Transformed price is: {precio_Stringtransformado}')
print(f'Final price with the discount is: {precio_Final}')
print(f'Discount: {descuento}')
print(f'Final price: {precio_Final}')
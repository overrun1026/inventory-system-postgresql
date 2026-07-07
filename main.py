from app.products.product_manager import ProductManager

manager = ProductManager()

while True:

    print("\n=== INVENTARIO ===")
    print("1. Agregar producto")
    print("2. Listar productos")
    print("3. Editar producto")
    print("4. Eliminar producto")
    print("5. Buscar producto")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        manager.agregar_producto()
        
    elif opcion == "2":
        manager.listar_productos()

    elif opcion == "3":
        manager.editar_producto()
    
    elif opcion == "4":
        manager.eliminar_producto()
    
    elif opcion == "5":
        manager.buscar_producto()

    elif opcion == "6":
        break

    else:
        print("Opción inválida")


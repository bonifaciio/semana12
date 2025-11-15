class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node  

   

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.key)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.key)

  

    def build_from_list(self, arr):
        for x in arr:
            self.insert(x)


    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

  

    def size(self):
        return self._size(self.root)

    def _size(self, node):
        if node is None:
            return 0
        return 1 + self._size(node.left) + self._size(node.right)

   
    def find_min(self):
        node = self.root
        if node is None:
            return None
        while node.left:
            node = node.left
        return node.key

    def find_max(self):
        node = self.root
        if node is None:
            return None
        while node.right:
            node = node.right
        return node.key

  

    def range_query(self, low, high):
        result = []
        self._range(self.root, low, high, result)
        return result

    def _range(self, node, low, high, result):
        if not node:
            return
        if low < node.key:
            self._range(node.left, low, high, result)
        if low <= node.key <= high:
            result.append(node.key)
        if high > node.key:
            self._range(node.right, low, high, result)

 

    def next_after(self, key):
        return self._next_after(self.root, key, None)

    def _next_after(self, node, key, succ):
        if not node:
            return succ
        if key < node.key:
            return self._next_after(node.left, key, node.key)
        else:
            return self._next_after(node.right, key, succ)




print("\n===== E1 — Build Manual =====")
tree1 = BST()
tree1.root = Node(50)
tree1.root.left = Node(30)
tree1.root.right = Node(70)
tree1.root.left.left = Node(20)
tree1.root.left.right = Node(40)
tree1.root.right.left = Node(60)
tree1.root.right.right = Node(80)

print("Inorder  :", tree1.inorder())
print("Preorder :", tree1.preorder())
print("Postorder:", tree1.postorder())


print("\n===== E2 — Insert Node =====")
tree2 = BST()
for x in [50, 30, 70, 20, 40, 60, 80]:
    tree2.insert(x)

print("Inorder:", tree2.inorder())


print("\n===== E3 — Build from Array =====")
tree3 = BST()
tree3.build_from_list([8, 3, 10, 1, 6, 14, 4, 7, 13])

print("Inorder :", tree3.inorder())
print("Preorder:", tree3.preorder())
print("Postorder:", tree3.postorder())


print("\n===== E4 — Search =====")
to_search = [1, 7, 14, 2, 9, 15]
for x in to_search:
    print(f"{x} -> {tree3.search(x)}")


print("\n===== E5 — Duplicados + métricas =====")
tree5 = BST()
for x in [5, 3, 7, 3, 7, 3, 8, 5]:
    tree5.insert(x)

print("Inorder:", tree5.inorder())
print("Size:", tree5.size())


# ===================== Extras ======================

print("\n=== EXTRA E1 — Biblioteca ===")
libros = BST()
titulos = ["Zorro", "Alicia", "Mundo", "Harry Potter", "Caperucita Roja"]
for t in titulos:
    libros.insert(t)

print("Catálogo ordenado:", libros.inorder())
print("Buscar Mundo:", libros.search("Mundo"))
print("Buscar Alicia:", libros.search("Alicia"))
print("Buscar El Quijote:", libros.search("El Quijote"))


print("\n=== EXTRA E2 — Tienda (SKU) ===")
tienda = BST()
SKUs = [150, 300, 450, 200, 380, 500]
for s in SKUs:
    tienda.insert(s)

print("Mínimo SKU:", tienda.find_min())
print("Máximo SKU:", tienda.find_max())
print("Rango 200–400:", tienda.range_query(200, 400))


print("\n=== EXTRA E3 — Universidad (DNI) ===")
uni = BST()
DNIs = [50123456, 49123456, 50123456, 47111111, 49123456]
for d in DNIs:
    uni.insert(d)

print("DNIs ordenados:", uni.inorder())
print("Total alumnos:", uni.size())


print("\n=== EXTRA E4 — Clínica (Citas) ===")
clinica = BST()
citas = [900, 930, 1000, 1030, 1100]
for c in citas:
    clinica.insert(c)

print("Agenda ordenada:", clinica.inorder())
print("next_after 930:", clinica.next_after(930))
print("next_after 1000:", clinica.next_after(1000))
print("next_after 1100:", clinica.next_after(1100))


print("\n=== EXTRA E5 — Fechas Biblioteca ===")
fechas = BST()
lista_fechas = [20251109, 20251111, 20251113, 20251115, 20251120]
for f in lista_fechas:
    fechas.insert(f)

print("Fechas entre 20251110–20251115:", fechas.range_query(20251110, 20251115))
 
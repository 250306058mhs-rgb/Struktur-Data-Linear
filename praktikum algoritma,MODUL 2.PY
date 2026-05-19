# # def balik_kata(kata):
# #     stack = []

# #     # push ke stack
# #     for huruf in kata:
# #         stack.append(huruf)

# #     hasil = ""

# #     # pop dari stack
# #     while stack:
# #         hasil += stack.pop()

# #     return hasil

# # # Contoh penggunaan
# # kata = input("Masukkan kata: ")
# # print("Hasil dibalik:", balik_kata(kata))

# # #studi kasus 2
# # from collections import deque

# # antrian = deque()

# # # enqueue
# # antrian.append("Andi")
# # antrian.append("Budi")
# # antrian.append("Citra")

# # print("Antrian awal:", list(antrian))

# # # dequeue
# # keluar = antrian.popleft()
# # print("Yang keluar:", keluar)

# # print("Antrian sekarang:", list(antrian))


# #studi kasus 3
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# class LinkedList:
#     def __init__(self):
#         self.head = None

#     def tambah(self, data):
#         node_baru = Node(data)

#         # jika list kosong
#         if self.head is None:
#             self.head = node_baru
#         else:
#             current = self.head
#             while current.next is not None:
#                 current = current.next
#             current.next = node_baru

#     def tampilkan(self):
#         current = self.head

#         # cek jika kosong
#         if current is None:
#             print("Linked List kosong")
#             return

#         while current is not None:
#             print(current.data, end=" -> ")
#             current = current.next
#         print("None")


# # Program utama
# if __name__ == "__main__":
#     ll = LinkedList()

#     ll.tambah("Andi")
#     ll.tambah("Budi")
#     ll.tambah("Citra")

#     print("Isi Linked List:")
#     ll.tampilkan()
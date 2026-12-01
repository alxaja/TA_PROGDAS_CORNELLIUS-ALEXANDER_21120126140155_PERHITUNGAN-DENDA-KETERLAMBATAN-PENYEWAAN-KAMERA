stack = []

kapasitas = int(input("Masukkan kapasitas stack: "))


def push(item):
    if len(stack) == kapasitas:
        print("\nStack sudah penuh!")
    else:
        stack.append(item)
        print(f"\n--> {item} ditambahkan ke Stack.")

def pop():
    if len(stack) > 0:
        item = stack.pop()
        print(f"\n--> {item} dihapus dari Stack.")
    else:
        print("\nStack masih kosong!")

def peek():
    if len(stack) > 0:
        print(f"\n--> Elemen teratas: {stack[-1]}")
    else:
        print("\nStack kosong.")

def display():
    if len(stack) > 0:
        print("\nIsi Stack:", end=" ")

        for i in range(len(stack) - 1, -1, -1):
            print(stack[i], end=" ")

        print()
    else:
        print("\nStack kosong.")

while True:
    print("\n=== Program STACK KelXX ===")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Lihat isi")
    print("5. Keluar")

    pilihan = int(input("Pilih menu: "))

    if pilihan == 1:
        data = input("Masukkan Data: ")
        push(data)

    elif pilihan == 2:
        pop()

    elif pilihan == 3:
        peek()

    elif pilihan == 4:
        display()

    elif pilihan == 5:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")c22e2e
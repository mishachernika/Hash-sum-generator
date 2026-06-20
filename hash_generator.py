import hashlib
import os


class HashGenerator:
    def __init__(self):
        self.history = []

    def calculate_md5(self, file_path):
        return self._calculate(file_path, hashlib.md5())

    def calculate_sha1(self, file_path):
        return self._calculate(file_path, hashlib.sha1())

    def calculate_sha256(self, file_path):
        return self._calculate(file_path, hashlib.sha256())

    def _calculate(self, file_path, hash_obj):
        try:
            with open(file_path, "rb") as f:
                while chunk := f.read(4096):
                    hash_obj.update(chunk)
            return hash_obj.hexdigest()
        except Exception as e:
            return f"Error: {e}"

    def get_file_info(self, file_path):
        name = os.path.basename(file_path)
        size = os.path.getsize(file_path)
        return name, size

    def save_to_file(self, data, filename="hashes.txt"):
        with open(filename, "a") as f:
            f.write(data + "\n")

    def add_history(self, record):
        self.history.append(record)

    def show_history(self):
        print("\n📜 ІСТОРІЯ ОБЧИСЛЕНЬ:")
        for i, item in enumerate(self.history, 1):
            print(f"{i}. {item}")


def print_menu():
    print("\n" + "=" * 45)
    print("        ГЕНЕРАТОР ХЕШ-СУМ ФАЙЛІВ")
    print("=" * 45)
    print("1. MD5")
    print("2. SHA1")
    print("3. SHA256")
    print("4. ВСІ ХЕШІ")
    print("5. Показати історію")
    print("0. Вихід")


def main():
    gen = HashGenerator()

    while True:
        print_menu()
        choice = input("\nВаш вибір: ")

        if choice == "0":
            print("Вихід...")
            break

        if choice == "5":
            gen.show_history()
            continue

        file_path = input("\nВведіть шлях до файлу: ").strip()

        if not os.path.exists(file_path):
            print("❌ Файл не існує!")
            continue

        name, size = gen.get_file_info(file_path)

        print(f"\n📄 Файл: {name}")
        print(f"📦 Розмір: {size} байт\n")

        result_text = f"Файл: {name} | Розмір: {size}\n"

        if choice == "1":
            h = gen.calculate_md5(file_path)
            print("MD5:", h)
            result_text += f"MD5: {h}"

        elif choice == "2":
            h = gen.calculate_sha1(file_path)
            print("SHA1:", h)
            result_text += f"SHA1: {h}"

        elif choice == "3":
            h = gen.calculate_sha256(file_path)
            print("SHA256:", h)
            result_text += f"SHA256: {h}"

        elif choice == "4":
            md5 = gen.calculate_md5(file_path)
            sha1 = gen.calculate_sha1(file_path)
            sha256 = gen.calculate_sha256(file_path)

            print("MD5:", md5)
            print("SHA1:", sha1)
            print("SHA256:", sha256)

            result_text += f"\nMD5: {md5}\nSHA1: {sha1}\nSHA256: {sha256}"

        else:
            print("❌ Невірний вибір")
            continue

        gen.save_to_file(result_text)
        gen.add_history(result_text)

        print("\n💾 Збережено у hashes.txt")


if __name__ == "__main__":
    main()
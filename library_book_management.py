import json
import os


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_issued": self.is_issued
        }

    @staticmethod
    def from_dict(data):
        book = Book(data["book_id"], data["title"], data["author"])
        book.is_issued = data.get("is_issued", False)
        return book


class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = {}
        self.load_data()

    def add_book(self, book):
        self.books[book.book_id] = book
        self.save_data()
        print("\n✔ Book added successfully!")

    def search_book(self, keyword):
        results = []
        keyword = keyword.lower()

        for book in self.books.values():
            if keyword in book.title.lower() or keyword in book.author.lower():
                results.append(book)
        return results

    def issue_book(self, book_id):
        if book_id in self.books:
            if not self.books[book_id].is_issued:
                self.books[book_id].is_issued = True
                self.save_data()
                print("\n✔ Book issued successfully!")
            else:
                print("\n⚠ Book is already issued!")
        else:
            print("\n❌ Book not found!")

    def return_book(self, book_id):
        if book_id in self.books:
            if self.books[book_id].is_issued:
                self.books[book_id].is_issued = False
                self.save_data()
                print("\n✔ Book returned successfully!")
            else:
                print("\n⚠ Book was not issued!")
        else:
            print("\n❌ Book not found!")

    def show_report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.is_issued)
        available = total - issued

        print("\n========== LIBRARY REPORT ==========")
        print(f"Total Books     : {total}")
        print(f"Issued Books    : {issued}")
        print(f"Available Books : {available}")
        print("===================================")

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(
                {bid: book.to_dict() for bid, book in self.books.items()},
                f,
                indent=4
            )

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    data = json.load(f)
                    self.books = {
                        bid: Book.from_dict(bdata)
                        for bid, bdata in data.items()
                    }
            except (json.JSONDecodeError, FileNotFoundError):
                self.books = {}


# ----------- MENU SYSTEM -------------
def main():
    lib = Library()

    while True:
        print("\n========== LIBRARY MENU ==========")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Report")
        print("6. Exit")
        print("==================================")

        choice = input("Enter choice: ")

        if choice == "1":
            bid = input("Enter ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            lib.add_book(Book(bid, title, author))

        elif choice == "2":
            keyword = input("Enter keyword: ")
            results = lib.search_book(keyword)

            if not results:
                print("\n❌ No books found!")
            else:
                print("\n--- Search Results ---")
                for b in results:
                    status = "Available" if not b.is_issued else "Issued"
                    print(f"{b.book_id} | {b.title} | {b.author} | {status}")

        elif choice == "3":
            bid = input("Enter Book ID: ")
            lib.issue_book(bid)

        elif choice == "4":
            bid = input("Enter Book ID: ")
            lib.return_book(bid)

        elif choice == "5":
            lib.show_report()

        elif choice == "6":
            print("\nGoodbye!")
            break

        else:
            print("\n❌ Invalid choice!")


if __name__ == "__main__":
    main()
from experta import *

class BookExpert(KnowledgeEngine):

    @DefFacts()
    def _initial_action(self):
        print("📚 Welcome to the Book Recommendation System!\n")

        yield Fact(likes_romance=input("Do you like romance? (yes/no): ").lower())
        yield Fact(likes_mystery=input("Do you like mystery? (yes/no): ").lower())
        yield Fact(likes_fantasy=input("Do you like fantasy? (yes/no): ").lower())
        yield Fact(prefers_happy_end=input("Do you prefer happy endings? (yes/no): ").lower())

    # ❤️ Romance + happy ending
    @Rule(Fact(likes_romance='yes'), Fact(prefers_happy_end='yes'))
    def romance_happy(self):
        print("\n✅ Recommended novels:")
        print("- Pride and Prejudice by Jane Austen")
        print("- Me Before You Jojo Moyes")
        print("- The Notebook Nicholas Sparks")
        print("- Twisted Series By Ana Huang")
    # 💔 Romance + sad ending
    @Rule(Fact(likes_romance='yes'), Fact(prefers_happy_end='no'))
    def romance_sad(self):
        print("\n✅ Recommended novels:")
        print("- Romeo and Juliet by William Shakespeare")
        print("- The Fault in Our Stars by John Green")

    # 🔍 Mystery
    @Rule(Fact(likes_mystery='yes'), NOT(Fact(likes_fantasy='yes')))
    def mystery(self):
        print("\n✅ Recommended novels:")
        print("- Sherlock Holmes by Arthur Conan Doyle")
        print("- Gone Girl by Gillian Flynn")
        print("- The Girl with the Dragon Tattoo by Stieg Larsson")

    # 🧙 Fantasy
    @Rule(Fact(likes_fantasy='yes'), NOT(Fact(likes_mystery='yes')))
    def fantasy(self):
        print("\n✅ Recommended novels:")
        print("- Harry Potter by J.K. Rowling")
        print("- The Hobbit by J.R.R. Tolkien")
        print("- The Name of the Wind by Patrick Rothfuss")
        print("- Lord of The Rings by J.R.R. Tolkien")
        print("- Forth Wings by Rebecca Yarros")

    # 🌌 Mystery + Fantasy
    @Rule(Fact(likes_mystery='yes'), Fact(likes_fantasy='yes'))
    def dark_fantasy(self):
        print("\n✅ Recommended novels:")
        print("- A Game of Thrones by George R.R. Martin")
        print("- The Witcher by Andrzej Sapkowski")
        print("- Ninth House by Leigh Bardugo")

    # 📚 Default
    @Rule(
        Fact(likes_romance='no'),
        Fact(likes_mystery='no'),
        Fact(likes_fantasy='no')
    )
    def default(self):
        print("\n✅ Recommended novels:")
        print("- The Alchemist by Paulo Coelho")
        print("- To Kill a Mockingbird by Harper Lee")
        print("- 1984 by George Orwell")
        print("- White nights by Fyodor Dostoevsky")


if __name__ == "__main__":
    engine = BookExpert()
    engine.reset()
    engine.run()
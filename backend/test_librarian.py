#!/usr/bin/env python3
"""
Test script for Smart Librarian AI
Testează funcționalitățile principale fără interfața grafică
"""

import os
import sys
from cli import SmartLibrarianCLI


def test_librarian():
    """Test the main functionality of Smart Librarian"""

    print("🧪 SMART LIBRARIAN AI - TEST SUITE")
    print("=" * 50)

    # Check if API key is set
    if not os.getenv(""):
        print("❌ EROARE: OPENAI_API_KEY nu este setat!")
        print("   Setează cheia API înainte de a rula testele:")
        print("   export OPENAI_API_KEY='your-api-key-here'")
        return False

    try:
        # Initialize librarian
        print("🚀 Inițializez Smart Librarian...")
        librarian = SmartLibrarianCLI()
        print("✅ Inițializare reușită!")

        # Test queries
        test_queries = [
            "Vreau o carte despre libertate și control social",
            "Ce-mi recomanzi dacă iubesc poveștile fantastice?",
            "Caut o carte despre dragoste și prejudecăți",
            "Vreau să citesc despre aventuri și prietenie",
            "fuck this shit"  # Test profanity filter
        ]

        print("\n🔍 Testez queries...")
        print("-" * 30)

        for i, query in enumerate(test_queries, 1):
            print(f"\n📝 Test {i}: '{query}'")
            print("🤖 Răspuns:")

            response = librarian.generate_recommendation(query)

            # Print first 200 characters of response
            if len(response) > 200:
                print(f"   {response[:200]}...")
            else:
                print(f"   {response}")

            print("✅ Test completat")

        # Test individual functions
        print("\n🔧 Testez funcțiile individuale...")
        print("-" * 30)

        # Test search function
        print("\n🔍 Test search_books:")
        books = librarian.search_books("fantasy adventure", n_results=2)
        print(f"   Găsite {len(books)} cărți:")
        for book in books:
            print(f"   - {book['title']}")

        # Test summary function
        print("\n📖 Test get_summary_by_title:")
        summary = librarian.get_summary_by_title("1984")
        print(f"   Rezumat pentru '1984': {summary[:100]}...")

        # Test profanity filter
        print("\n🚫 Test profanity filter:")
        is_profane = librarian.filter_profanity("This is a clean message")
        print(f"   Clean message detectat ca profan: {is_profane}")

        is_profane = librarian.filter_profanity("This is fucking terrible")
        print(f"   Profane message detectat ca profan: {is_profane}")

        print("\n🎉 TOATE TESTELE AU FOST COMPLETATE CU SUCCES!")
        return True

    except Exception as e:
        print(f"❌ EROARE în timpul testării: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_interactive_test():
    """Run an interactive test session"""

    print("\n🎮 MOD INTERACTIV DE TESTARE")
    print("=" * 40)
    print("Poți testa manual chatbotul. Scrie 'exit' pentru a ieși.")

    try:
        librarian = SmartLibrarianCLI()

        while True:
            query = input("\n👤 Întrebarea ta: ").strip()

            if query.lower() in ['exit', 'quit', 'q']:
                print("👋 Testare încheiată!")
                break

            if not query:
                continue

            print("\n🤖 Smart Librarian:")
            print("-" * 20)
            response = librarian.generate_recommendation(query)
            print(response)

    except KeyboardInterrupt:
        print("\n👋 Testare întreruptă!")
    except Exception as e:
        print(f"❌ Eroare: {e}")


def main():
    """Main test function"""

    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        run_interactive_test()
    else:
        success = test_librarian()

        if success:
            print("\n💡 Pentru testare interactivă, rulează:")
            print("   python test_librarian.py --interactive")
        else:
            sys.exit(1)


if __name__ == "__main__":
    main()
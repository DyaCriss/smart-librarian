
import os
import json
import sys
from typing import List, Dict, Optional
import openai
import chromadb
from chromadb.config import Settings
import speech_recognition as sr
import pyttsx3
from datetime import datetime

# Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")
openai.api_key = OPENAI_API_KEY


class SmartLibrarianCLI:
    def __init__(self):
        self.client = openai.OpenAI(api_key=OPENAI_API_KEY)
        self.chroma_client = chromadb.PersistentClient(path="../chroma_db")
        self.collection = None
        self.book_summaries_dict = self.load_book_summaries()
        self.tts_engine = None
        self.speech_recognizer = None
        self.voice_mode = False
        self.setup_vector_store()
        self.setup_voice_components()

    def setup_voice_components(self):
        """Initialize Text-to-Speech and Speech-to-Text components"""
        try:
            # Text to Speech
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 150)  # Speed
            self.tts_engine.setProperty('volume', 0.8)  # Volume

            # Speech to Text
            self.speech_recognizer = sr.Recognizer()
            print("✅ Componentele vocale au fost inițializate cu succes!")
        except Exception as e:
            print(f"⚠️ Componentele vocale nu sunt disponibile: {e}")

    def load_book_summaries(self) -> Dict[str, str]:
        """Load detailed book summaries for the tool function"""
        return {
            "1984": (
                "Romanul lui George Orwell descrie o societate distopică aflată sub controlul total al statului. "
                "Oamenii sunt supravegheați constant de „Big Brother, iar gândirea liberă este considerată crimă."
            "Winston Smith, personajul principal, încearcă să reziste acestui regim opresiv. "
            "Este o poveste despre libertate, adevăr și manipulare ideologică."
            ),
            "The Hobbit": (
                "Bilbo Baggins, un hobbit confortabil și fără aventuri, este luat prin surprindere "
                "atunci când este invitat într-o misiune de a recupera comoara piticilor păzită de dragonul Smaug. "
                "Pe parcursul călătoriei, el descoperă curajul și resursele interioare pe care nu știa că le are. "
                "Povestea este plină de creaturi fantastice, prietenii neașteptate și momente tensionate."
            ),
            "To Kill a Mockingbird": (
                "Harper Lee prezintă povestea Scoutei Finch într-un orășel din Sudul Americii în anii 1930. "
                "Tatăl ei, avocatul Atticus Finch, apără un bărbat de culoare acuzat pe nedrept. "
                "Cartea explorează teme de rasism, nevinovăție pierdută și curajul moral. "
                "Este o lecție puternică despre empatie și dreptate într-o societate prejudiciată."
            ),
            "Pride and Prejudice": (
                "Jane Austen creează o comedie romantică despre Elizabeth Bennet și mândrul Mr. Darcy. "
                "Povestea explorează teme de clasă socială, căsătorie și prima impresie greșită. "
                "Elizabeth trebuie să-și depășească prejudecățile, iar Darcy să-și învingă mândria. "
                "Este o critică spirituală a societății englezești din secolul al XIX-lea."
            ),
            "The Great Gatsby": (
                "F. Scott Fitzgerald prezintă epoca Jazz-ului prin ochii lui Nick Carraway. "
                "Jay Gatsby își construiește o identitate falsă pentru a o reconquista pe Daisy. "
                "Romanul critică visul american și obsesia pentru bogăție și statut social. "
                "Este o tragedie despre speranță, iluzie și corupția moralei americane."
            ),
            "Harry Potter and the Philosopher's Stone": (
                "J.K. Rowling introduce lumea magică prin ochii lui Harry Potter, un băiat orfan. "
                "Harry descoperă că este un vrăjitor și începe aventurile la școala Hogwarts. "
                "Împreună cu Ron și Hermione, el se confruntă cu forțele întunericului. "
                "Povestea explorează teme de prietenie, curaj și lupta dintre bine și rău."
            ),
            "The Lord of the Rings": (
                "Tolkien creează o epopee fantastică despre lupta împotriva răului absolut. "
                "Frodo Baggins trebuie să distrugă Inelul Puterii pentru a salva Pământul de Mijloc. "
                "Povestea celebrează prietenia, sacrificiul și puterea celor mici de a schimba lumea. "
                "Este o alegorie complexă despre război, putere și speranță."
            ),
            "Dune": (
                "Frank Herbert construiește un univers science fiction pe planeta deșertică Arrakis. "
                "Paul Atreides devine liderul unei revoluții galactice și profetul unui popor. "
                "Romanul explorează teme de ecologie, religie, politică și puterea premonițiilor. "
                "Este o meditație profundă despre conducere și consecințele puterii absolute."
            ),
            "The Catcher in the Rye": (
                "J.D. Salinger prezintă trei zile din viața adolescentului rebel Holden Caulfield. "
                "După excluderea de la școală, Holden rătăcește prin New York căutând autenticitate. "
                "Romanul explorează alienarea, tranziția către maturitate și critica conformității sociale. "
                "Este o voce iconică a frustrării adolescentine și a căutării identității."
            ),
            "One Hundred Years of Solitude": (
                "García Márquez urmărește șapte generații ale familiei Buendía în orașul imaginar Macondo. "
                "Romanul îmbină realismul magic cu istoria Americii Latine. "
                "Explorează teme de solitudine, destinul ciclic și mitologia familială. "
                "Este o capodoperă a literaturii care redefinește narațiunea tradițională."
            ),
            "Brave New World": (
                "Aldous Huxley imaginează o societate futuristă controlată prin plăcere și condiționare. "
                "Bernard Marx și John 'Sălbaticul' se confruntă cu o lume fără emoții autentice. "
                "Romanul critică consumismul, tehnologia și pierderea umanității. "
                "Este o profeție sumbră despre o utopie care devine distopie."
            )
        }

    def create_book_summaries_file(self) -> str:
        """Create the book summaries file for vector store"""
        summaries = [
            "## Title: 1984\nA dystopian story about a totalitarian society controlled by surveillance, propaganda, and thought police. Winston Smith, the protagonist, secretly rebels against the system in search of truth and freedom. Themes: control, freedom, surveillance, totalitarianism.",

            "## Title: The Hobbit\nBilbo Baggins embarks on an unexpected journey with dwarves to reclaim their treasure from the dragon Smaug. Along the way, he discovers courage and inner strength he never knew he had. Themes: adventure, courage, friendship, personal growth.",

            "## Title: To Kill a Mockingbird\nSet in 1930s Alabama, Scout Finch watches her father defend a Black man falsely accused of rape. The story explores racism, moral courage, and the loss of innocence. Themes: justice, racism, morality, coming of age.",

            "## Title: Pride and Prejudice\nElizabeth Bennet and Mr. Darcy overcome their initial misunderstandings and social prejudices to find love. A witty critique of 19th century English society and marriage customs. Themes: love, social class, prejudice, women's independence.",

            "## Title: The Great Gatsby\nNick Carraway observes the tragic story of Jay Gatsby's obsession with Daisy Buchanan in 1920s America. A critique of the American Dream and the corruption of wealth. Themes: American Dream, love, wealth, moral decay.",

            "## Title: Harry Potter and the Philosopher's Stone\nOrphaned Harry Potter discovers he's a wizard and begins his magical education at Hogwarts. He uncovers the truth about his parents' death and faces the dark wizard Voldemort. Themes: friendship, magic, good vs evil, belonging.",

            "## Title: The Lord of the Rings\nFrodo Baggins must destroy the One Ring to save Middle-earth from the Dark Lord Sauron. An epic tale of friendship, sacrifice, and the triumph of good over evil. Themes: friendship, sacrifice, good vs evil, heroism.",

            "## Title: Dune\nOn the desert planet Arrakis, Paul Atreides becomes a messianic leader in a galactic struggle for the spice melange. A complex tale of politics, religion, and ecology. Themes: power, destiny, ecology, politics.",

            "## Title: The Catcher in the Rye\nTeenager Holden Caulfield wanders New York City after being expelled from prep school, struggling with depression and alienation. A coming-of-age story about authenticity and belonging. Themes: alienation, authenticity, adolescence, mental health.",

            "## Title: One Hundred Years of Solitude\nThe multi-generational saga of the Buendía family in the fictional town of Macondo. A masterpiece of magical realism exploring Latin American history and culture. Themes: solitude, family, magical realism, cyclical time.",

            "## Title: Brave New World\nIn a future society, people are conditioned from birth for their roles and controlled through pleasure and drugs. Bernard Marx and John the Savage question this world. Themes: technology, freedom, conformity, humanity."
        ]
        return "\n\n".join(summaries)

    def setup_vector_store(self):
        """Initialize ChromaDB with book summaries"""
        try:
            self.collection = self.chroma_client.get_collection("book_summaries")
            print("✅ Baza de date existentă încărcată cu succes!")
        except:
            print("📚 Creez baza de date cu cărți...")
            self.collection = self.chroma_client.create_collection(
                name="book_summaries",
                metadata={"description": "Book summaries for recommendation"}
            )

            summaries_text = self.create_book_summaries_file()
            documents = summaries_text.split("\n\n")

            ids = []
            clean_documents = []
            for doc in documents:
                if "## Title:" in doc:
                    title = doc.split("## Title:")[1].split("\n")[0].strip()
                    ids.append(title.replace(" ", "_").lower())
                    clean_documents.append(doc)

            self.collection.add(
                documents=clean_documents,
                ids=ids
            )
            print("✅ Baza de date creată și populată cu succes!")

    def get_summary_by_title(self, title: str) -> str:
        """Tool function to get detailed summary by exact title"""
        if title in self.book_summaries_dict:
            return self.book_summaries_dict[title]
        else:
            for book_title, summary in self.book_summaries_dict.items():
                if title.lower() in book_title.lower() or book_title.lower() in title.lower():
                    return summary
            return f"Îmi pare rău, nu am găsit un rezumat pentru cartea '{title}'."

    def search_books(self, query: str, n_results: int = 3) -> List[str]:
        """Search for books using semantic similarity"""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results['documents'][0] if results['documents'] else []

    def filter_offensive_language(self, text: str) -> bool:
        """Simple offensive language filter"""
        offensive_words = ["fuck", "shit", "damn", "pula", "muie", "cacat"]
        return any(word in text.lower() for word in offensive_words)

    def speak_text(self, text: str):
        """Convert text to speech"""
        if self.tts_engine:
            try:
                print("🔊 Redau audio...")
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"⚠️ Eroare TTS: {e}")
        else:
            print("⚠️ Text-to-Speech nu este disponibil")

    def listen_for_speech(self) -> Optional[str]:
        """Convert speech to text"""
        if not self.speech_recognizer:
            print("⚠️ Speech-to-Text nu este disponibil")
            return None

        try:
            with sr.Microphone() as source:
                print("🎤 Ascult... Vorbește acum!")
                audio = self.speech_recognizer.listen(source, timeout=5, phrase_time_limit=10)

            print("🔄 Procesez vocea...")
            text = self.speech_recognizer.recognize_google(audio, language='ro-RO')
            print(f"📝 Am înțeles: {text}")
            return text

        except sr.WaitTimeoutError:
            print("⏰ Timeout - nu am detectat vorbire")
            return None
        except sr.UnknownValueError:
            print("❓ Nu am putut înțelege ce ai spus")
            return None
        except Exception as e:
            print(f"⚠️ Eroare STT: {e}")
            return None

    def get_recommendation(self, user_query: str) -> str:
        """Main function to get book recommendations"""
        if self.filter_offensive_language(user_query):
            return "Îmi pare rău, dar nu pot procesa mesaje cu limbaj ofensator. Te rog să reformulezi întrebarea într-un mod respectuos."

        search_results = self.search_books(user_query)

        if not search_results:
            return "Îmi pare rău, nu am găsit cărți potrivite pentru cererea ta. Poți încerca să reformulezi întrebarea?"

        context = "\n".join(search_results[:2])

        tools = [
            {
                "type": "function",
                "function": {
                    "name": "get_summary_by_title",
                    "description": "Get detailed summary for a specific book title",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {
                                "type": "string",
                                "description": "The exact title of the book"
                            }
                        },
                        "required": ["title"]
                    }
                }
            }
        ]

        messages = [
            {
                "role": "system",
                "content": f"""Ești un bibliotecar inteligent care recomandă cărți. 
                Folosește contextul furnizat pentru a recomanda o singură carte care se potrivește cel mai bine cu cererea utilizatorului.

                Context disponibil:
                {context}

                Instrucțiuni:
                1. Recomandă doar o singură carte din context
                2. Explică de ce această carte se potrivește cu cererea
                3. Folosește funcția get_summary_by_title pentru a obține rezumatul detaliat
                4. Răspunde în română, într-un stil conversațional și prietenos
                """
            },
            {
                "role": "user",
                "content": user_query
            }
        ]

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=messages,
                tools=tools,
                tool_choice="auto",
                temperature=0.7
            )

            message = response.choices[0].message

            if message.tool_calls:
                for tool_call in message.tool_calls:
                    if tool_call.function.name == "get_summary_by_title":
                        args = json.loads(tool_call.function.arguments)
                        title = args.get("title", "")
                        detailed_summary = self.get_summary_by_title(title)

                        messages.append({
                            "role": "assistant",
                            "content": message.content,
                            "tool_calls": [tool_call.dict()]
                        })
                        messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": detailed_summary
                        })

                        final_response = self.client.chat.completions.create(
                            model="gpt-4",
                            messages=messages + [{
                                "role": "system",
                                "content": "Acum prezintă recomandarea finală incluzând și rezumatul detaliat obținut."
                            }],
                            temperature=0.7
                        )

                        return final_response.choices[0].message.content

            return message.content

        except Exception as e:
            return f"A apărut o eroare la procesarea cererii: {str(e)}"

    def print_header(self):
        """Print welcome message and instructions"""
        print("=" * 60)
        print("📚 SMART LIBRARIAN - CLI Version")
        print("=" * 60)
        print("Bun venit la bibliotecarul tău AI!")
        print("Îmi poți spune ce fel de cărți îți plac și îți voi recomanda ceva potrivit.")
        print()
        print("Comenzi disponibile:")
        print("  📝 Scrie întrebarea ta direct")
        print("  🎤 'voice' - Activează modul vocal")
        print("  📊 'stats' - Afișează statistici")
        print("  💡 'examples' - Exemple de întrebări")
        print("  🚪 'quit' sau 'exit' - Ieșire")
        print("=" * 60)
        print()

    def print_examples(self):
        """Print example questions"""
        examples = [
            "Vreau o carte despre libertate și control social.",
            "Ce-mi recomanzi dacă iubesc poveștile fantastice?",
            "Ce este 1984?",
            "Vreau o carte despre prietenie și magie",
            "Ce recomanzi pentru cineva care iubește povești de război?",
            "Caut o poveste romantică din secolul 19",
            "Recomandă-mi o carte science fiction"
        ]

        print("\n💡 Exemple de întrebări:")
        print("-" * 40)
        for i, example in enumerate(examples, 1):
            print(f"{i}. {example}")
        print("-" * 40)

    def print_stats(self):
        """Print application statistics"""
        print("\n📊 Statistici:")
        print("-" * 30)
        print(f"Cărți în baza de date: {len(self.book_summaries_dict)}")
        print(f"Modul vocal: {'Activ' if self.voice_mode else 'Inactiv'}")
        print(f"TTS disponibil: {'Da' if self.tts_engine else 'Nu'}")
        print(f"STT disponibil: {'Da' if self.speech_recognizer else 'Nu'}")
        print(f"Timp curent: {datetime.now().strftime('%H:%M:%S')}")
        print("-" * 30)

    def run(self):
        """Main CLI loop"""
        self.print_header()

        while True:
            try:
                if self.voice_mode:
                    print("\n🎤 Modul vocal activ - vorbește sau scrie 'text' pentru modul text")
                    user_input = input("Tastă Enter pentru a începe să vorbești sau scrie comanda: ").strip()

                    if user_input.lower() == 'text':
                        self.voice_mode = False
                        print("📝 Modul text activat")
                        continue
                    elif user_input == '':
                        # Voice input
                        spoken_text = self.listen_for_speech()
                        if spoken_text:
                            user_input = spoken_text
                        else:
                            continue
                    # else use typed input
                else:
                    user_input = input("\n📝 Tu: ").strip()

                if not user_input:
                    continue

                # Handle commands
                command = user_input.lower()

                if command in ['quit', 'exit', 'q']:
                    print("\n👋 La revedere! Mulțumesc că ai folosit Smart Librarian!")
                    break

                elif command == 'voice':
                    if self.speech_recognizer:
                        self.voice_mode = True
                        print("🎤 Modul vocal activat! Acum poți vorbi cu mine.")
                    else:
                        print("⚠️ Modul vocal nu este disponibil. Verifică instalarea pyaudio și SpeechRecognition.")
                    continue

                elif command == 'stats':
                    self.print_stats()
                    continue

                elif command == 'examples':
                    self.print_examples()
                    continue

                # Get recommendation
                print("\n🤔 Mă gândesc la cea mai bună recomandare...")
                response = self.get_recommendation(user_input)

                print(f"\n🤖 Smart Librarian: {response}")

                # Ask if user wants audio
                if self.tts_engine:
                    audio_choice = input("\n🔊 Vrei să asculți răspunsul? (y/n): ").strip().lower()
                    if audio_choice in ['y', 'yes', 'da']:
                        self.speak_text(response)

            except KeyboardInterrupt:
                print("\n\n👋 La revedere!")
                break
            except Exception as e:
                print(f"\n❌ A apărut o eroare: {e}")


def main():
    """Entry point"""
    if not OPENAI_API_KEY or OPENAI_API_KEY == "your-openai-api-key-here":
        print("❌ Eroare: Te rog să setezi OPENAI_API_KEY în variabilele de mediu")
        print("Export: export OPENAI_API_KEY='your-key-here'")
        sys.exit(1)

    try:
        librarian = SmartLibrarianCLI()
        librarian.run()
    except Exception as e:
        print(f"❌ Eroare la inițializare: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
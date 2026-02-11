import PyPDF2

from gtts import gTTS

from pathlib import Path

import os


class PDFToAudiobookGTTS:

    def __init__(self, language='en'):

        self.language = language

    def extract_text_from_pdf(self, pdf_path):

        """Extract text from PDF file"""

        print(f"Reading PDF: {pdf_path}")

        try:

            with open(pdf_path, 'rb') as file:

                pdf_reader = PyPDF2.PdfReader(file)

                total_pages = len(pdf_reader.pages)

                print(f"Total pages: {total_pages}")

                text = ""

                for page_num in range(total_pages):
                    page = pdf_reader.pages[page_num]

                    page_text = page.extract_text()

                    text += page_text + "\n"

                    print(f"Extracted page {page_num + 1}/{total_pages}")

                return text



        except Exception as e:

            print(f"Error reading PDF: {e}")

            return None

    def text_to_audio(self, text, output_path):

        """Convert text to audio using Google TTS"""

        print("Converting text to speech with Google TTS...")

        try:

            tts = gTTS(text=text, lang=self.language, slow=False)

            tts.save(output_path)

            print(f"Audio saved to: {output_path}")

            return True



        except Exception as e:

            print(f"Error converting to audio: {e}")

            return False

    def convert_pdf_to_audiobook(self, pdf_path, output_path="audiobook.mp3"):

        """Main conversion function"""

        # Extract text

        text = self.extract_text_from_pdf(pdf_path)

        if not text or not text.strip():
            print("No text extracted from PDF")

            return False

        print(f"\nExtracted {len(text)} characters")

        print(f"Estimated words: {len(text.split())}")

        # Convert to audio

        success = self.text_to_audio(text, output_path)

        if success:

            print("\nConversion complete!")

            # Ask to play

            play = input("Play audiobook now? (y/n): ").lower() == 'y'

            if play:

                if os.name == 'nt':  # Windows

                    os.system(f'start {output_path}')

                elif os.name == 'posix':  # macOS/Linux

                    os.system(f'open {output_path}' if os.uname().sysname == 'Darwin'

                              else f'xdg-open {output_path}')

        return success


def main():
    print("=" * 50)

    print("PDF to Audiobook Converter (Google TTS)")

    print("=" * 50)

    pdf_path = input("\nEnter PDF file path: ").strip()

    if not Path(pdf_path).exists():
        print("Error: File not found!")

        return

    output_path = input("Enter output filename (default: audiobook.mp3): ").strip()

    if not output_path:
        output_path = "audiobook.mp3"

    converter = PDFToAudiobookGTTS()

    converter.convert_pdf_to_audiobook(pdf_path, output_path)


if __name__ == "__main__":
    main()
import webbrowser

class Compiler:
    def open_compiler(self, language):
        urls = {
            "python": "https://www.programiz.com/python-programming/online-compiler/",
            "c": "https://www.programiz.com/c-programming/online-compiler/",
            "c plus plus": "https://www.programiz.com/cpp-programming/online-compiler/",
            "java": "https://www.programiz.com/java-programming/online-compiler/"
        }

        language = language.lower()
        if language in urls:
            webbrowser.open(urls[language])
            return True
        return False

class Ceaser:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        decoding(self.file)
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        encoding(self.file)
        self.file.close()
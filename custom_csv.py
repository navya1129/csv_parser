"""
custom_csv.py
Custom CSV Reader and Writer from scratch.
"""

class CustomCsvReader:
    def __init__(self, file_path, delimiter=","):
        self.file = open(file_path, "r", encoding="utf-8")
        self.delimiter = delimiter
        self.eof = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.eof:
            self.file.close()
            raise StopIteration

        row = []
        field = []
        in_quotes = False

        while True:
            char = self.file.read(1)

            if char == "":
                self.eof = True
                break

            if char == '"':
                next_char = self.file.read(1)
                if in_quotes and next_char == '"':
                    field.append('"')
                else:
                    in_quotes = not in_quotes
                    if next_char:
                        self.file.seek(self.file.tell() - 1)

            elif char == self.delimiter and not in_quotes:
                row.append("".join(field))
                field = []

            elif char == "\n" and not in_quotes:
                break

            else:
                field.append(char)

        if field or row:
            row.append("".join(field))
            return row

        self.file.close()
        raise StopIteration


class CustomCsvWriter:
    def __init__(self, file_path, delimiter=","):
        self.file = open(file_path, "w", encoding="utf-8", newline="")
        self.delimiter = delimiter

    def _escape_field(self, field):
        needs_quotes = (
            self.delimiter in field or
            '"' in field or
            "\n" in field
        )

        field = field.replace('"', '""')

        if needs_quotes:
            field = f'"{field}"'

        return field

    def writerows(self, rows):
        for row in rows:
            escaped = [self._escape_field(str(f)) for f in row]
            self.file.write(self.delimiter.join(escaped) + "\n")

    def close(self):
        self.file.close()

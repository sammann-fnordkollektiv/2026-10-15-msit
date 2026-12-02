'''
📌 Task:
Write a Python function that:
✅ Accepts a time string in this format: "14:34"
✅ Converts the time from GMT+0 to GMT+4
✅ Returns the new time as a string.

💡 Examples:
"14:34" ➡ "18:34"
"22:34" ➡ "02:34"

🧠 Guidelines:
Keep in mind our 3 golden rules:
🔹 A function should do one thing.
🔹 A function should be short.
🔹 A function should be specific, but not too specific.

'''

DELIMITER=":"
PADDING = "0"
WIDTH = 2

def convert_to_gmt_plus_4(time_str: str) -> str:
    gmt_plus_4 = reformat(plus_four(decompose(time_str)))
    return gmt_plus_4

def reformat(hours_minutes: tuple) -> str:
    formatted = f"{format_(hours_minutes[0])}{DELIMITER}{hours_minutes[1]}"
    return formatted

def plus_four(hours_minutes: tuple) -> tuple:
    modified = (int(hours_minutes[0]) + 4) % 24
    return modified, hours_minutes[1]
    
def decompose(time_str: str) -> tuple:
    decomposed = hours, minutes = time_str.split(":")
    return decomposed

def format_(hours:str) -> str:
    return f"{hours:{PADDING}{WIDTH}d}"
    
assert convert_to_gmt_plus_4("14:34") == "18:34"
assert convert_to_gmt_plus_4("22:34") == "02:34"

class Converter:

    def __init__(self, delimiter: str, padding: str, width: int):
        self.hours = ""
        self.minutes = ""
        self.result = ""
        self.delimiter = delimiter
        self.padding = padding
        self.width = width
    
    def set_gmt0(self, gmt0: str):
        self.hours, self.minutes = tuple(map(int, gmt0.split(self.delimiter)))
        return self
    
    def add_hours(self, hours: int):
        self.hours = (self.hours + hours) % 24
        return self
    
    def show_result(self):
        self.result = f"{self.format_hours()}{self.delimiter}{self.minutes}"
        return self.result
    
    def format_hours(self):
        return f"{self.hours:{self.padding}{self.width}d}"

def other_convert_to_gmt_plus_4(time_str: str) -> str:
    return (
        Converter(
            DELIMITER,
            PADDING,
            WIDTH)
        .set_gmt0(time_str)
        .add_hours(4)
        .show_result()        
    )
    
assert other_convert_to_gmt_plus_4("14:34") == "18:34"
assert other_convert_to_gmt_plus_4("22:34") == "02:34"

# video assignment

def get_grades(grades: list, amount: int, from_the_top = True) -> list:
    result = sorted(grades, reverse = from_the_top)
    return result[:amount]

grades = [80, 90, 65, 10, 47, 12, 97, 23, 67, 23, 45, 23, 46, 67, 32]

print(get_grades(grades, 5))
print(get_grades(grades, 10, False))
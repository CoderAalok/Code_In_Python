import re
NUMBER_PATTERN = r'\d+'

class ASCII:
    def capital_letter(self, nums):
        ascii_map = {}
        
        if nums:
            for num in nums:
                ascii_map[num] = chr(int(num))
        else:
            for num in range(65, 91):
                ascii_map[num] = chr(num)

        for num, letter in ascii_map.items():
            print(f"{num} : {letter}")
            

    def small_letter(self, nums):
        ascii_map = {}
        
        if nums:
            for num in nums:
                ascii_map[num] = chr(int(num))
        else:
            for num in range(97, 123):
                ascii_map[num] = chr(num)

        for num, letter in ascii_map.items():
            print(f"{num} : {letter}")
            


LETTERS = {
    'CAPITAL': ASCII().capital_letter, 
    'SMALL': ASCII().small_letter
}

def main():
    isTrue = True
    while isTrue:
        print("Bot: Hi! I'm ASIIC value converter into Alphabets: ")
        user = input("You: ").strip().upper()
        number = re.findall(NUMBER_PATTERN, user) # list of numbers

        for value in user.split():
            if LETTERS.get(value):
                print(number)
                LETTERS[value](number)
                return 
                
        else:
            print(f"Sorry! I cannot help you to convert '{user}' into ASIIC")
            isTrue = False

if __name__ == "__main__":
    main()
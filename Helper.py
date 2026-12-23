import re
NUMBER_PATTERN = r'\d+'

class ASCII:
    def capital_letter(self, nums):
        if nums and all(65 <= int(n) <= 90 for n in nums):
            for num in nums:
                print(f"{num} : {chr(int(num))}")
        
        # By default
        else:
            for num in range(65, 91):
                print(f"{num} : {chr(num)}")


    def small_letter(self, nums):
        if nums and all(97 <= int(n) <= 122 for n in nums):
            for num in nums:
                print(f"{num} : {chr(int(num))}")
        
        # By default
        else:
            for num in range(97, 123):
                print(f"{num} : {chr(num)}")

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
                LETTERS[value](number)
                return
        else:
            print(f"Sorry! I cannot help you to convert '{user}' into ASIIC")
            isTrue = False

if __name__ == "__main__":
    main()
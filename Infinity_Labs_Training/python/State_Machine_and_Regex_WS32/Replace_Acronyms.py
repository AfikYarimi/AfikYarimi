import re

acronyms_table = {'Computer Sciences': 'CS', 'Artificial Intelligence': 'AI'}

def main():
    file_path = 'sample_text.txt'
    with open(file_path, 'r') as file:
        text = file.read()
        for meaning, acronym in acronyms_table.items():
            text = re.sub(meaning, acronym, text)
            text = re.sub(acronym, meaning + ' (' + acronym + ')', text, count=1)
        with open('new_text.txt', 'w') as new_file:
            new_file.write(text)

if __name__ == '__main__':
    main()
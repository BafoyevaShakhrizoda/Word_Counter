def count_words_in_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            words = content.split()
            word_count = len(words)
            print(f"The file '{file_path}' contains {word_count} words.")
            return word_count
    except FileNotFoundError:
        print(f"Error:The fiel '{file_path}' was not found.")
        return 0
    except IOError:
        print(f"Error:An error occurred while reading the file '{file_path}'.")
        return 0
    
    if __name__ =="__main__":
        file_path = input('Enter the path to the txt file:')
        count_words_in_file(file_path)
    
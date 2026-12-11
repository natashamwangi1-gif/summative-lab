import string


def clean_words(text):
    words=[]
    for raw_word in text.lower().split():

        cleaned=raw_word.strip (string.punctuation)
        if cleaned !="":
            words.append(cleaned)

    return words

def count_specific_word(text, search_word):
    if text =="" or search_word =="":
        return 0

    words = clean_words(text)
    target =search_word.lower().strip(string.punctuation)
    count=0

    for word in words:
        if word== target:
            count +=1

    return count

def identify_common(text):
    if text.strip() =="" :
        return None

    words = clean_words(text)
    if len(words)== 0:
        return None

    word_counts ={}
    for word in words:
        if word in word_counts:
            word_counts[word]+= 1
        else:
            word_counts[word]=1

    most_common =None
    highest_count=0

    for word, count in word_counts.items():
        if count > highest_count:
            highest_count=count
            most_common=word

    return most_common

def  calculate_average(text):
    if text.strip()=="":
        return 0

    words =clean_words(text)
    if len(words)==0:
        return 0

    total_letters=0
    for word in words:
        clean_chars="" 
        for char in word:
            if char.isalnum():
                clean_chars+=char
        total_letters+= len (clean_chars)

    return total_letters/len(words)

def count_pars(text):
    if text.strip() =="":
        return 1

    raw_pars=text.strip().split("/n/n")
    paragraphs=[]

    for p in raw_pars:
        if p.strip()!="":
            paragraphs.append(p)

    return len(paragraphs)

def count_sentences(text):
    if text.strip()=="":
        return 1

    sentence_count=0
    for char in text:
        if char =="." or char== "!" or char=="?":
            sentence_count +=1

    if sentence_count==0:
        return 1
    else:
        return sentence_count

def main():
    filename="news_article.txt"

    with open(filename, "r", encoding="utf-8")as file:
        article_text =file.read()

    search_word=""
    while search_word =="":
        search_word=input("Enter a word to search for:").strip()
        if search_word=="":
            print("please type a word.")


    print("Word count:", count_specific_word(article_text, search_word))
    print("Most common words:", identify_common(article_text))
    print("Average word length:", round(calculate_average(article_text), 2))
    print("paragraphs:", count_pars(article_text))
    print("sentences:", count_sentences(article_text))         

if __name__ =="__main__":
    main()    


        


            




    
            

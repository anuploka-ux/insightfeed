# Question 1: To find the count of the words in  a list
## Returns top 3 words.

def count_of_words(words):
    count_value = {}
    for i in words:
        count = words.count(i)
        count_value[i] = count
    #print(count_value)
    return dict(sorted(count_value.items(), key=lambda item: item[1], reverse=True)[:3])
   
   
words = ["apple", "banana", "apple","orange","orange","peaches","peaches","peaches"]

print(count_of_words(words))

#Question 2 
# Finding the number of likes for a post by each user 
def no_of_posts(posts):
    
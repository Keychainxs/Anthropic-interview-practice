import collections


class solution: 
    
    def __init__(self): 
        
        pass 
    
    def word_counts(self, text: str) -> dict[str, int]: 
        
        """
        to_lowercase = "".join(text.lowercase().split())
        
        temp_var = collections.Counter(to_lowercase) 
         
        return temp_var 
        
        """
        to_lowercase = text.lower().split()
        
        word_dict = dict(collections.Counter(to_lowercase))
        
        return word_dict
    
    def unique_items(self, items: list[str]) -> list[str]: 
        
        ''' 
        result = [] 
        
        my_set = set() 
        for every element in items: 
        
            if every_element not in my_set: 
                result.append(every_element)
            
            my_set.add(every element)

        return result        
        '''
        result = [] 
        my_set = set() 
        for every_element in items: 
        
            if every_element not in my_set: 
                result.append(every_element)
            
            my_set.add(every_element)

        return result


if __name__ == "__main__": 
    
    result = solution() 
    
    word_count = result.word_counts("Cat cat dog")
    
    unique_items = result.unique_items(["apple", "banana", "apple", "orange"]) 
    
    print(word_count) 
    print(unique_items) 
        
    
    
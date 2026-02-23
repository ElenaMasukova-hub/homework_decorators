from functools import wraps
from datetime import datetime
import os

def logger(old_function):
    @wraps(old_function)
    def new_function(*args, **kwargs):
        path = 'flat_iterator.log'
        dt = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        result = old_function(*args, **kwargs)
        log_string = f'{dt}. {old_function.__name__} called with args: {args}, kwargs: {kwargs} -> {result}\n'
        
        with open(path, 'a', encoding='utf-8') as f:
            f.write(log_string)
        return result
    return new_function

class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = []

    def __iter__(self):
        self.stack = self.list_of_list[::-1]  
        return self
    
    @logger  
    def __next__(self):
        while self.stack:
            item = self.stack.pop()
            if isinstance(item, list):
                self.stack.extend(reversed(item))
            else:
                return item
        raise StopIteration

def test_flat_with_logger():

    if os.path.exists('flat_iterator.log'):
        os.remove('flat_iterator.log')
    
    list_of_lists = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]
    
    iterator = FlatIterator(list_of_lists)
    flat_list = list(iterator)
    expected = ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    
    assert flat_list == expected, f"Ожидали {expected}, получили {flat_list}"
    assert os.path.exists('flat_iterator.log'), "Лог файл НЕ создан!"
    
    with open('flat_iterator.log', 'r', encoding='utf-8') as f:
        log_content = f.read()
        assert '__next__' in log_content, "Логгер не сработал!"
    
    print("FlatIterator с логгером РАБОТАЕТ!")
    print("Лог записан в flat_iterator.log")
    print(f"Элементов в логе: {len(log_content.splitlines())} строк")

if __name__ == '__main__':
    test_flat_with_logger()
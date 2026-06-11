import string 
import itertools
import time

alphabet = string.ascii_lowercase

def param(verbose=True):
    counter = {}
    def timer(func):
        counter [func.__name__] = 0
        def wrap(*args, ** kwarqs):
            start = time.perf_counter()
            result = func(*args, ** kwarqs)
            end = time.perf_counter()
            nonlocal counter
            counter [func.__name__] += 1
            if verbose:
                print(f"Func (func.__name__) took: {end -start}, times {counter}")
            return result

        return wrap 
    
    return timer

@param(verbose=True)
def word_generation(n=5):
    return list(itertools.product(alphabet, repeat=n))

# word_generation = timer(word_generation)

word_generation()
word_generation()
word_generation()
word_generation()
word_generation()
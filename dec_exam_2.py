import string
import itertools
import time

alphabet = string.ascii_lowercase

def cache(func):
    storage = {}

    def wrap(*args, **kwargs):
        key = (func.__name__, args, frozenset(kwargs.items()))

        if key not in storage:
            storage[key] = func(*args, **kwargs)

        return storage[key]

    return wrap


def param(verbose=True):
    counter = {}

    def timer(func):
        counter[func.__name__] = 0

        def wrap(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            end = time.perf_counter()

            counter[func.__name__] += 1

            if verbose:
                print(f"Func {func.__name__} took: {end - start:.6f}s, times {counter}")

            return result

        return wrap

    return timer


@param(verbose=True)
@cache
def word_generation(n=5):
    return list(itertools.product(alphabet, repeat=n))


word_generation(n=3)
word_generation(n=3)
word_generation(n=3)
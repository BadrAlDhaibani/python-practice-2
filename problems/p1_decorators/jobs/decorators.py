"""Reusable wrappers for jobs.

Both functions below are placeholders so the tests can import them. PROBLEM.md
says what each one has to become.
"""
import functools

def counted(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


def retry(attempts, exceptions=(Exception,)):
    if attempts < 1:
        raise ValueError
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for _ in range(attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    last_error = err
            raise last_error
        return wrapper
    return decorator
            

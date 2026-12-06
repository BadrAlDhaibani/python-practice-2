"""Helpers for `with` blocks.

Everything below is a placeholder so the tests can import it. PROBLEM.md says what
each one has to become.
"""
from contextlib import contextmanager

class Transaction:
    def __init__(self, connection):
        self.connection = connection

    def __enter__(self):
        self.connection.begin()
        return self.connection

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            self.connection.commit()
        else:
            self.connection.rollback()
        return False

@contextmanager
def temporary_item(mapping, key, value):
    try:
        if key in mapping:
            previous = mapping[key]
            mapping[key] = value
        else:
            previous = None
            mapping[key] = value
        yield previous
    finally:
        if previous is None:
            del mapping[key]
        else:
            mapping[key] = previous

@contextmanager
def ignoring(*exception_types):
    try:
        yield
    except exception_types as err:
        pass

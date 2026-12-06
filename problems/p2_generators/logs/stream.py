"""Streaming versions of the log tools.

Every function below is a placeholder so the tests can import it. PROBLEM.md says
what each one has to become.
"""


def parse(lines):
    for l in lines:
        l = l.strip()
        if l == '':
            continue
        level, _, message = l.partition(' ')
        yield (level, message)


def only(entries, level):
    for e in entries:
        if e[0] == level:
            yield e


def batched(items, size):
    result = []
    if size < 1:
        raise ValueError
    for i in items:
        result.append(i)
        if len(result) == size:
            yield result
            result = []
    if result:
        yield result


def running_total(numbers):
    running = 0
    for n in numbers:
        running += n
        yield running


def chain_sources(*sources):
    for s in sources:
        yield from s


def error_messages(lines):
    for l in only(parse(lines), 'ERROR'):
        yield l[1]

"""CI failure triage from log text."""
RULES = [
    ('test', ('assertionerror', 'failed test', 'pytest')),
    ('dependency', ('modulenotfounderror', 'no matching distribution', 'npm err')),
    ('syntax', ('syntaxerror', 'parse error')),
    ('timeout', ('timed out', 'timeout')),
]


def triage_log(log):
    text = log.lower()
    for category, needles in RULES:
        if any(n in text for n in needles):
            return {'category': category, 'next_step': f'Investigate the {category} failure first.'}
    return {'category': 'unknown', 'next_step': 'Read the first error in the log.'}


def main():
    print(triage_log('ModuleNotFoundError: requests'))


if __name__ == '__main__':
    main()

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import triage_log


def test_triage_log():
    assert triage_log('SyntaxError: bad')['category'] == 'syntax'
    assert triage_log('job timed out')['category'] == 'timeout'
    assert triage_log('mystery')['category'] == 'unknown'

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import triage_log

print(triage_log('AssertionError in test_login'))



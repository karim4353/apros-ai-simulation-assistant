"""Apros adapter skeleton (template).
This adapter uses file-based exchange. It will **NOT** call Apros unless configured by the user.
Placeholders: $[APROS_PATH], $[FORTUM_CONTACT], $[LICENSE_PLACEHOLDER]
"""
import os, time, subprocess
from pathlib import Path


def confirm(prompt='Confirm action (yes/no): '):
    ans = input(prompt)
    return ans.strip().lower() in ('y','yes')


def run_apros_case(case_config_path, apros_path='$[APROS_PATH]'):
    """Template: write input file, invoke Apros CLI, read outputs.
    This function will *not* run unless the user edits apros_path and confirms execution.
    """
    print('APROS adapter called. This is a template.')
    if apros_path == '$[APROS_PATH]':
        raise RuntimeError('APROS_PATH is a placeholder. Configure with your Apros binary path.')
    if not confirm('Proceed to invoke external Apros process? Type "yes" to continue: '):
        raise RuntimeError('User cancelled external invocation.')
    input_file = Path(case_config_path)
    output_file = input_file.with_suffix('.out.csv')
    subprocess.run([apros_path, str(input_file)], check=False)
    for i in range(60):
        if output_file.exists():
            break
        time.sleep(1)
    if not output_file.exists():
        raise RuntimeError('Expected output file not found: ' + str(output_file))
    import pandas as pd
    df = pd.read_csv(output_file)
    return df
